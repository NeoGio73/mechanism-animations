# Symmetry numbers and chirality of every species (2026-12-01)

From each reaction's `00_inputs/symmetry.toml` (rule of J. Picione, SI entry 16). σ: proper rotations (identity included) within 0.01 Å; ORCA: the point group and σ ORCA printed and used; mirror distance: all-atom RMSD of the mirror image laid onto the structure (chiral above 0.1 Å); correction: RT ln(σ/σ_ORCA) − RT ln 2 if chiral, 298.15 K. The first table of each reaction lists the species whose free energy enters a reported value; the second lists every other frequency output of the folder (attempt folders left out).

## SN2, hydroxide + bromomethane

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS | `01_stationary/ts/ts.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| reactant complex | `02_irc/true_irc/end_check_all/backward/opt.out` | C1, 1 | 1 | no | 0.0005 | +0.00 |
| product complex | `01_stationary/product_complex/product_complex.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| hydroxide | `01_ts/fragments/hydroxide/hydroxide.out` | C(inf)v, 1 | 1 | no | 0.0000 | +0.00 |
| bromomethane | `01_ts/fragments/bromomethane/bromomethane.out` | Cs, 1 | 3 | no | 0.0001 | +2.72 |
| methanol | `01_ts/fragments/methanol/methanol.out` | C1, 1 | 1 | no | 0.0093 | +0.00 |
| bromide | `01_ts/fragments/bromide/bromide.out` | atom, 1 | 1 | no | 0.0000 | +0.00 | single atom, no frequency job: G from the standard formulas (pipeline/thermo.atom), no rotation
| hydroxide, gas (solvation check) | `03_solvation/gas/hydroxide/hydroxide.out` | C(inf)v, 1 | 1 | no | 0.0000 | +0.00 |
| bromomethane, gas (solvation check) | `03_solvation/gas/bromomethane/bromomethane.out` | C3v, 3 | 3 | no | 0.0000 | +0.00 |
| methanol, gas (solvation check) | `03_solvation/gas/methanol/methanol.out` | C1, 1 | 1 | no | 0.0037 | +0.00 |
| bromide, gas (solvation check) | `03_solvation/gas/bromide/bromide.out` | atom, 1 | 1 | no | 0.0000 | +0.00 | single atom, no frequency job: G from the standard formulas (pipeline/thermo.atom), no rotation

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_stationary/reactant_complex/reactant_complex.out` | Cs, 1 | 1 | no | 0.0000 |
| `02_irc/smoketest_continuation/backward/h0001/j.out` | C1, 1 | 1 | no | 0.0006 |
| `02_irc/true_irc/end_check_all/forward/opt.out` | Cs, 1 | 1 | no | 0.0000 |

## Cyanide + acetone

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS | `01_stationary/ts/ts.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| reactant complex | `01_stationary/reactant_complex/reactant_complex.out` | C1, 1 | 1 | no | 0.4244 | +0.00 | J. Picione, 2026-12-02: the reactant complex counts as one structure, no mirror-image factor (as acetone). Its two mirror images are separated by at most about 0.9 kJ/mol in E, below RT (2.48 kJ/mol at 298.15 K): the Cs structure 02_irc/true_irc/end_check/backward/opt (68.0i and 31.8i cm-1) lies 0.92 kJ/mol above this complex in E.
| product complex | `01_stationary/product_complex/product_complex.out` | C1, 1 | 1 | no | 0.0061 | +0.00 |
| cyanide | `01_ts/fragments/cyanide/cyanide.out` | C(inf)v, 1 | 1 | no | 0.0000 | +0.00 |
| acetone | `01_ts/fragments/acetone/acetone_min.out` | C1, 1 | 2 | no | 0.3637 | +1.72 | J. Picione, 2026-12-02: acetone is treated as C2v (sigma 2, no mirror-image factor). The minimum is a C2 structure with both methyls turned about 12 deg the same way, but the C2v methyl-rotation saddle between its two mirror images lies far below RT, so they are one molecule (B3LYP pilot: 0.17 kJ/mol, 76.8i cm-1; working level, C2v-held job 01_ts/fragments/acetone/c2v of 2026-12-02: 0.19 kJ/mol in E, 93.1i cm-1, the same stationary point as the first optimization acetone.out).
| alkoxide | `01_ts/fragments/acetone_cyanohydrin_alkoxide/acetone_cyanohydrin_alkoxide.out` | C1, 1 | 1 | no | 0.0076 | +0.00 |
| alkoxide·(H₂O)3 OOO (explicit-water test, kept) | `04_explicit_water/opt/alkoxide_w3/OOO/alkoxide_w3_OOO_min.out` | C1, 1 | 1 | yes | 0.3244 | -1.72 |
| cyanide·(H₂O)1 N (explicit-water test, not kept) | `04_explicit_water/opt/cyanide_w1/N/cyanide_w1_N.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| cyanide·(H₂O)1 C (explicit-water test, kept) | `04_explicit_water/opt/cyanide_w1/C/cyanide_w1_C.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| ts·(H₂O)1 O (explicit-water test, kept) | `04_explicit_water/opt/ts_w1/O/ts_w1_O.out` | C1, 1 | 1 | yes | 0.8715 | -1.72 |
| alkoxide·(H₂O)1 O (explicit-water test, kept) | `04_explicit_water/opt/alkoxide_w1/O/alkoxide_w1_O.out` | C1, 1 | 1 | yes | 1.1849 | -1.72 |
| alkoxide·(H₂O)1 N (explicit-water test, not kept) | `04_explicit_water/opt/alkoxide_w1/N/alkoxide_w1_N_min.out` | C1, 1 | 1 | no | 0.0537 | +0.00 |
| cyanide·(H₂O)2 NN (explicit-water test, not kept) | `04_explicit_water/opt/cyanide_w2/NN/cyanide_w2_NN_min.out` | C1, 1 | 1 | yes | 0.4383 | -1.72 |
| cyanide·(H₂O)2 NC (explicit-water test, kept) | `04_explicit_water/opt/cyanide_w2/NC/cyanide_w2_NC.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| ts·(H₂O)2 OO (explicit-water test, kept) | `04_explicit_water/opt/ts_w2/OO/ts_w2_OO.out` | C1, 1 | 1 | no | 0.0101 | +0.00 |
| ts·(H₂O)2 NN (explicit-water test, not kept) | `04_explicit_water/opt/ts_w2/NN/ts_w2_NN.out` | C1, 1 | 1 | yes | 0.4862 | -1.72 |
| ts·(H₂O)2 ON (explicit-water test, not kept) | `04_explicit_water/opt/ts_w2/ON/ts_w2_ON.out` | C1, 1 | 1 | yes | 0.9128 | -1.72 |
| alkoxide·(H₂O)2 OO (explicit-water test, kept) | `04_explicit_water/opt/alkoxide_w2/OO/alkoxide_w2_OO_min.out` | C1, 1 | 1 | yes | 1.1972 | -1.72 |
| alkoxide·(H₂O)2 NN (explicit-water test, not kept) | `04_explicit_water/opt/alkoxide_w2/NN/alkoxide_w2_NN.out` | C1, 1 | 1 | yes | 0.5873 | -1.72 |
| alkoxide·(H₂O)2 ON (explicit-water test, not kept) | `04_explicit_water/opt/alkoxide_w2/ON/alkoxide_w2_ON.out` | C1, 1 | 1 | yes | 1.1114 | -1.72 |
| cyanide·(H₂O)3 NNN (explicit-water test, not kept) | `04_explicit_water/opt/cyanide_w3/NNN/cyanide_w3_NNN.out` | C1, 1 | 1 | yes | 0.6099 | -1.72 |
| cyanide·(H₂O)3 NNC (explicit-water test, kept) | `04_explicit_water/opt/cyanide_w3/NNC/cyanide_w3_NNC_retry.out` | C1, 1 | 1 | yes | 0.3963 | -1.72 |
| cyanide·(H₂O)3 CCC (explicit-water test, not kept) | `04_explicit_water/opt/cyanide_w3/CCC/cyanide_w3_CCC.out` | C1, 1 | 1 | yes | 0.6579 | -1.72 |
| ts·(H₂O)3 OOO (explicit-water test, not kept) | `04_explicit_water/opt/ts_w3/OOO/ts_w3_OOO.out` | C1, 1 | 1 | yes | 1.3572 | -1.72 |
| ts·(H₂O)3 OON (explicit-water test, kept) | `04_explicit_water/opt/ts_w3/OON/ts_w3_OON.out` | C1, 1 | 1 | no | 0.0685 | +0.00 |
| ts·(H₂O)3 ONN (explicit-water test, not kept) | `04_explicit_water/opt/ts_w3/ONN/ts_w3_ONN.out` | C1, 1 | 1 | yes | 1.2423 | -1.72 |
| alkoxide·(H₂O)3 OON (explicit-water test, not kept) | `04_explicit_water/opt/alkoxide_w3/OON/alkoxide_w3_OON.out` | C1, 1 | 1 | yes | 1.1154 | -1.72 |
| alkoxide·(H₂O)3 ONN (explicit-water test, not kept) | `04_explicit_water/opt/alkoxide_w3/ONN/alkoxide_w3_ONN.out` | C1, 1 | 1 | yes | 0.9338 | -1.72 |

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_ts/fragments/acetone/acetone.out` | C1, 1 | 2 | no | 0.0090 |
| `01_ts/fragments/acetone/c2v/acetone_c2v.out` | C1, 1 | 2 | no | 0.0022 |
| `02_irc/true_irc/end_check/backward/opt.out` | Cs, 1 | 1 | no | 0.0002 |
| `02_irc/true_irc/end_check/backward/opt_tight.out` | C1, 1 | 1 | yes | 0.3849 |
| `02_irc/true_irc/end_check_all/forward/opt.out` | C1, 1 | 1 | no | 0.0086 |
| `04_explicit_water/opt/alkoxide_w1/N/alkoxide_w1_N.out` | C1, 1 | 1 | no | 0.0091 |
| `04_explicit_water/opt/alkoxide_w2/OO/alkoxide_w2_OO.out` | C1, 1 | 1 | yes | 1.2009 |
| `04_explicit_water/opt/alkoxide_w3/OOO/alkoxide_w3_OOO.out` | C1, 1 | 1 | yes | 0.2960 |
| `04_explicit_water/opt/cyanide_w2/CC/cyanide_w2_CC.out` | C1, 1 | 1 | yes | 0.4946 |
| `04_explicit_water/opt/cyanide_w2/CC/cyanide_w2_CC_min.out` | C1, 1 | 1 | yes | 0.5041 |
| `04_explicit_water/opt/cyanide_w2/NN/cyanide_w2_NN.out` | C1, 1 | 1 | yes | 0.4743 |
| `04_explicit_water/opt/cyanide_w3/NCC/cyanide_w3_NCC.out` | C1, 1 | 1 | yes | 0.4812 |
| `04_explicit_water/opt/cyanide_w3/NCC/cyanide_w3_NCC_min.out` | C1, 1 | 1 | yes | 0.4903 |
| `04_explicit_water/opt/cyanide_w3/NCC/cyanide_w3_NCC_retry.out` | C1, 1 | 1 | yes | 0.4808 |
| `04_explicit_water/opt/cyanide_w3/NNC/cyanide_w3_NNC.out` | C1, 1 | 1 | yes | 0.4401 |
| `04_explicit_water/opt/cyanide_w3/NNC/cyanide_w3_NNC_min.out` | C1, 1 | 1 | yes | 0.4215 |
| `04_explicit_water/opt/ts_w1/N/ts_w1_N.out` | C1, 1 | 1 | yes | 0.4511 |

## Diels–Alder, butadiene + ethylene

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS | `01_stationary/ts/ts.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| reactant complex | `02_irc/true_irc/end_check_all/backward/opt_tight.out` | C1, 1 | 1 | no | 0.5827 | +0.00 | J. Picione, 2026-12-02: the reactant complex counts as one structure, no mirror-image factor (as acetone). Its two mirror images are separated by 0.63 kJ/mol in E, below RT (2.48 kJ/mol at 298.15 K): the Cs structure 02_irc/true_irc/end_check_all/backward/opt (one imaginary frequency, 92.7i cm-1) lies 0.63 kJ/mol above it in E.
| product complex | `01_stationary/product_complex/product_complex.out` | C1, 1 | 1 | no | 0.0078 | +0.00 |
| ethylene | `01_ts/fragments/ethylene/ethylene.out` | D2h, 4 | 4 | no | 0.0000 | +0.00 |
| s-trans butadiene (zero) | `01_ts/fragments/butadiene_s-trans/butadiene_s-trans.out` | C2h, 2 | 2 | no | 0.0000 | +0.00 |
| gauche butadiene (conformer on record) | `01_ts/fragments/butadiene_s-cis/butadiene_s-cis.out` | C1, 1 | 2 | no | 0.5774 | +1.72 | J. Picione, 2026-12-03: gauche butadiene counts as one structure (sigma 2, no mirror-image factor), as acetone. Its mirror images interconvert through the planar s-cis saddle (C2v, 123.3i cm-1), 1.80 kJ/mol above it in E in SMD toluene (01_ts/fragments/butadiene_s-cis/planar, 2026-12-02), below RT at 298 K (2.48 kJ/mol).
| cyclohexene | `01_ts/fragments/cyclohexene/cyclohexene.out` | C1, 1 | 2 | yes | 0.4782 | +0.00 |
| TS, gas (Arrhenius fit) | `03_gas_phase/opt/ts/ts.out` | Cs, 1 | 1 | no | 0.0000 | +0.00 |
| ethylene, gas | `03_gas_phase/opt/ethylene/ethylene.out` | D2h, 4 | 4 | no | 0.0000 | +0.00 |
| s-trans butadiene, gas | `03_gas_phase/opt/butadiene_s-trans/butadiene_s-trans.out` | C2h, 2 | 2 | no | 0.0000 | +0.00 |
| gauche butadiene, gas | `03_gas_phase/opt/butadiene_gauche/butadiene_gauche.out` | C1, 1 | 2 | no | 0.6012 | +1.72 | J. Picione, 2026-12-03: gauche butadiene counts as one structure in the gas phase as well (sigma 2, no mirror-image factor in the conformer mixture of pipeline/gas_conf.py). The gas-phase planar s-cis saddle (03_gas_phase/opt/butadiene_planar, C=C-C=C held at 0 deg, 137.2i cm-1, 2026-12-03) lies 2.19 kJ/mol above it in E (3.30 kJ/mol in G at 298 K), below RT at 760 K (6.32 kJ/mol), his condition.

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_stationary/reactant_complex/reactant_complex.out` | C1, 1 | 1 | yes | 0.3475 |
| `01_ts/fragments/butadiene_s-cis/planar/planar.out` | C1, 1 | 2 | no | 0.0007 |
| `01_ts/fragments/cyclohexene/boat/boat.out` | C1, 1 | 1 | no | 0.0136 |
| `02_irc/true_irc/end_check_all/backward/opt.out` | C1, 1 | 1 | no | 0.0018 |
| `02_irc/true_irc/end_check_all/forward/opt.out` | C1, 1 | 1 | no | 0.0019 |
| `03_gas_phase/opt/butadiene_planar/butadiene_planar.out` | C1, 1 | 2 | no | 0.0004 |

## E2, ethoxide + 2-bromopropane

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS | `01_stationary/ts/ts.out` | C1, 1 | 1 | yes | 0.7856 | -1.72 |
| reactant complex | `02_irc/true_irc/end_check/backward/opt.out` | C1, 1 | 1 | yes | 0.7703 | -1.72 |
| product complex | `02_irc/true_irc/end_check/forward/opt.out` | C1, 1 | 1 | yes | 1.0899 | -1.72 |
| ethoxide | `01_ts/fragments/ethoxide/ethoxide.out` | C1, 1 | 1 | no | 0.0010 | +0.00 |
| 2-bromopropane | `01_ts/fragments/2-bromopropane/2-bromopropane.out` | C1, 1 | 1 | no | 0.0030 | +0.00 |
| propene | `01_ts/fragments/propene/propene.out` | C1, 1 | 1 | no | 0.0012 | +0.00 |
| ethanol (gauche, reference) | `01_ts/fragments/ethanol/ethanol.out` | C1, 1 | 1 | yes | 0.4519 | -1.72 |
| ethanol, trans (conformer on record) | `01_ts/fragments/ethanol_trans/ethanol_trans.out` | C1, 1 | 1 | no | 0.0046 | +0.00 |
| bromide | `01_ts/fragments/bromide/bromide.out` | atom, 1 | 1 | no | 0.0000 | +0.00 | single atom, no frequency job: G from the standard formulas (pipeline/thermo.atom), no rotation

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_stationary/product_complex/product_complex.out` | C1, 1 | 1 | yes | 1.0551 |
| `01_stationary/reactant_complex/reactant_complex.out` | C1, 1 | 1 | yes | 0.7991 |

## Tertiary hydride shift

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS | `01_stationary/ts/ts.out` | C1, 1 | 1 | yes | 0.4634 | -1.72 | Nearest C2 axis 0.048 Å (all-atom RMSD), above the 0.01 Å tolerance: sigma = 1 (J. Picione, 2026-12-01). The C2 structure is the bridged minimum itself, 0.010 kJ/mol below this TS, so the departure from C2 is what makes this a separate stationary point, not noise.
| open cation (both path ends; 135 K comparison) | `01_stationary/open_cation/open_cation.out` | C1, 1 | 1 | yes | 0.6701 | -1.72 |
| cation (zero) | `01_ts/fragments/dimethylbutyl_cation/dimethylbutyl_cation.out` | C1, 1 | 1 | yes | 0.6767 | -1.72 |
| cation, H shifted (product) | `01_ts/fragments/dimethylbutyl_cation_shifted/dimethylbutyl_cation_shifted.out` | C1, 1 | 1 | yes | 0.6767 | -1.72 |
| rotamer, C3–H along the p orbital (on record) | `01_ts/fragments/rotamer_h_perp/rotamer_h_perp.out` | C1, 1 | 1 | yes | 0.6888 | -1.72 |
| rotamer, C3–H in the plane (on record) | `01_ts/fragments/rotamer_h_plane/rotamer_h_plane.out` | C1, 1 | 1 | yes | 0.6740 | -1.72 |

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_stationary/bridged/bridged.out` | C1, 1 | 1 | yes | 0.6835 |
| `02_irc/true_irc/backward/h0001/j.out` | C1, 1 | 1 | yes | 0.2150 |
| `02_irc/true_irc/end_check/backward/opt.out` | C1, 1 | 1 | yes | 0.6807 |
| `02_irc/true_irc/end_check/forward/opt.out` | C1, 1 | 2 | yes | 0.4666 |

## Secondary hydride shift

| Species | Output (reaction folder) | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) | Correction (kJ/mol) |
|---|---|---|---|---|---|---|
| TS of the path shown | `01_stationary/ts/ts.out` | C1, 1 | 1 | yes | 0.7150 | -1.72 |
| secondary_eclip_irc (path start) | `02_irc/true_irc/end_check/backward/opt.out` | C1, 1 | 1 | yes | 0.2122 | -1.72 |
| tertiary_irc (path end) | `02_irc/true_irc/end_check/forward/opt.out` | C1, 1 | 1 | yes | 0.4005 | -1.72 |
| secondary_anti (zero) | `01_stationary/secondary_anti/secondary_anti.out` | C1, 1 | 1 | yes | 0.5474 | -1.72 |
| ts_anti_rotation (own barrier of the anti form) | `01_stationary/ts_anti_rotation/ts/ts.out` | C1, 1 | 1 | yes | 0.5299 | -1.72 |
| tertiary, tight optimization (on record) | `01_stationary/tertiary/tertiary_tight.out` | C1, 1 | 1 | yes | 0.4573 | -1.72 |

Other frequency outputs in the folder (not in any reported value):

| Output | ORCA: point group, σ | σ | Chiral | Mirror distance (Å) |
|---|---|---|---|---|
| `01_stationary/methyl_shift_scan/highest_freq/freq.out` | C1, 1 | 1 | yes | 0.5799 |
| `01_stationary/secondary_eclip/secondary_eclip.out` | C1, 1 | 1 | yes | 0.2382 |
| `01_stationary/tertiary/tertiary.out` | C1, 1 | 1 | yes | 0.4492 |
| `01_stationary/ts_anti_eclip/ts_pos/minus/minus.out` | C1, 1 | 1 | yes | 0.5817 |
| `01_stationary/ts_anti_eclip/ts_pos/plus/plus.out` | C1, 1 | 1 | yes | 0.5499 |
| `01_stationary/ts_anti_eclip/ts_pos/ts/ts.out` | C1, 1 | 1 | yes | 0.5609 |
| `01_stationary/ts_anti_rotation/minus/minus.out` | C1, 1 | 1 | yes | 0.4048 |
| `01_stationary/ts_anti_rotation/plus/plus.out` | C1, 1 | 1 | yes | 0.5502 |
| `01_stationary/ts_methyl_shift/minus/minus.out` | C1, 1 | 1 | yes | 0.5504 |
| `01_stationary/ts_methyl_shift/plus/plus.out` | C1, 1 | 1 | yes | 0.5494 |
| `01_stationary/ts_methyl_shift/ts/ts.out` | C1, 1 | 1 | yes | 0.5602 |
| `02_irc/true_irc/backward/h0001/j.out` | C1, 1 | 1 | yes | 0.6072 |
| `02_irc/ts_anti_rotation_irc/end_backward/opt.out` | C1, 1 | 1 | yes | 0.5470 |
| `02_irc/ts_anti_rotation_irc/end_forward/opt.out` | C1, 1 | 1 | yes | 0.4162 |
