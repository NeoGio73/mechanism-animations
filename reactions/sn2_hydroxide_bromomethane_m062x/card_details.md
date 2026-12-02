# Card details: SN2, hydroxide + bromomethane

## Energies at every level (same M06-2X-D3(0)/ma-def2-SVP geometries, SMD water)

| Level | ΔE‡ from separated reactants | ΔE‡ from the reactant complex | Reaction energy ΔrE | ΔG‡ from separated reactants (298 K, 1 M) | ΔG‡ from the reactant complex (298 K) | Reaction free energy ΔrG (298 K, 1 M) |
|---|---|---|---|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | 61.1 kJ/mol (14.6 kcal/mol) | 67.4 kJ/mol (16.1 kcal/mol) | −130.2 kJ/mol (−31.1 kcal/mol) | 88.8 kJ/mol (21.2 kcal/mol) | 74.9 kJ/mol (17.9 kcal/mol) | −112.5 kJ/mol (−26.9 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | 63.7 kJ/mol (15.2 kcal/mol) | 70.4 kJ/mol (16.8 kcal/mol) | −114.1 kJ/mol (−27.3 kcal/mol) | 91.4 kJ/mol (21.8 kcal/mol) | 78.0 kJ/mol (18.6 kcal/mol) | −96.4 kJ/mol (−23.0 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | 69.9 kJ/mol (16.7 kcal/mol) | 75.3 kJ/mol (18.0 kcal/mol) | −105.8 kJ/mol (−25.3 kcal/mol) | 97.6 kJ/mol (23.3 kcal/mol) | 82.8 kJ/mol (19.8 kcal/mol) | −88.1 kJ/mol (−21.0 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | 49.0 kJ/mol (11.7 kcal/mol) | 53.8 kJ/mol (12.9 kcal/mol) | −102.4 kJ/mol (−24.5 kcal/mol) | 76.7 kJ/mol (18.3 kcal/mol) | 61.3 kJ/mol (14.7 kcal/mol) | −84.7 kJ/mol (−20.2 kcal/mol) |
| **Measured** | — | — | — | 94.9 kJ/mol (22.7 kcal/mol) | — | −100.8 kJ/mol (−24.1 kcal/mol) |

ΔG adds the M06-2X-D3(0)/ma-def2-SVP thermal corrections (298.15 K, quasi-RRHO) to each level's electronic energies, and the 1 atm → 1 M standard-state correction for steps that change the number of molecules; the reactant complex → TS step needs none.

Free energies count rotational symmetry numbers and mirror images (A. Fernández-Ramos, B. A. Ellingson, R. Meana-Pañeda, J. M. C. Marques and D. G. Truhlar, Theor. Chem. Acc. 2007, 118, 813–826): each species' free energy is ORCA's plus RT ln(σ/σ_ORCA), σ being the number of rotations that map the structure onto itself, minus RT ln 2 if the structure is chiral (its mirror image lies more than 0.1 Å from it), because its two mirror images count separately. Symmetry number different from ORCA's: bromomethane (σ = 3; ORCA used 1).

Measured ΔG‡: from rates measured in water at 292.69–322.91 K (Eyring fit); measured ΔrG: from tabulated standard formation free energies (water).

## Computed − measured

| Level | ΔG‡ from separated reactants | Reaction free energy ΔrG |
|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | −6.1 kJ/mol (−1.5 kcal/mol) | −11.7 kJ/mol (−2.8 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | −3.5 kJ/mol (−0.8 kcal/mol) | +4.4 kJ/mol (+1.0 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | +2.7 kJ/mol (+0.7 kcal/mol) | +12.7 kJ/mol (+3.0 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | −18.2 kJ/mol (−4.4 kcal/mol) | +16.1 kJ/mol (+3.8 kcal/mol) |

## The measured value: source and derivation

Experiment: k₂(HO⁻ + CH₃Br, water) measured at six temperatures, 292.69–322.91 K (E. A. Moelwyn-Hughes, Proc. R. Soc. Lond. A 1949, 196, 540–553, doi:10.1098/rspa.1949.0044, Table 5; NaOH in water, rates corrected for the competing reaction with water). An Eyring fit of the six points gives ΔH‡ = 93.7 kJ/mol (22.4 kcal/mol), ΔS‡ = −4.1 J mol⁻¹ K⁻¹ (−1.0 cal mol⁻¹ K⁻¹) and ΔG‡(298.15 K, 1 M) = 94.9 kJ/mol (22.7 kcal/mol). 298 K lies inside the measured range, so no extrapolation is involved. The paper's Table 9 gives k₂(298.1 K) = 1.435 × 10⁻⁴ L mol⁻¹ s⁻¹, A = 1.04 × 10¹³ L mol⁻¹ s⁻¹ and Ea = 96.2 ± 0.6 kJ/mol (23.0 ± 0.15 kcal/mol). The same values are summarized in I. Fells and E. A. Moelwyn-Hughes, J. Chem. Soc. 1959, 398, doi:10.1039/JR9590000398 (Table 11, p. 408) and R. H. Bathgate and E. A. Moelwyn-Hughes, J. Chem. Soc. 1959, 2642, doi:10.1039/JR9590002642 (Table 12, p. 2646). Review: W. Mabey and T. Mill, J. Phys. Chem. Ref. Data 1978, 7, 383–415, doi:10.1063/1.555572. Reaction free energy in water (298.15 K; tables use 1 mol/kg, the calculation 1 mol/L; the 2 → 2 reaction makes the difference vanish): ΔrG° = −100.8 ± 0.4 kJ/mol (−24.1 kcal/mol), from standard formation free energies in the NBS tables (D. D. Wagman et al., J. Phys. Chem. Ref. Data 1982, 11, Suppl. 2): OH⁻(ao) −157.244 kJ/mol (p. 2-38), Br⁻(ao) −103.96 kJ/mol (p. 2-50), CH₃OH(ao) −175.31 kJ/mol (p. 2-84), CH₃Br(g) −25.9 kJ/mol (p. 2-88). CH₃Br(aq) is not tabulated: the gas value plus its hydration, +4.70 kJ/mol from the Henry constant 1.5 × 10⁻³ mol m⁻³ Pa⁻¹ (J. B. Burkholder et al., JPL Publication 19-5, 2019, as compiled by R. Sander, Atmos. Chem. Phys. 2023, 23, 10901–12440, doi:10.5194/acp-23-10901-2023); the measured Henry constants (1.3–1.8 × 10⁻³) give the ± 0.4 kJ/mol, and FreeSolv (D. L. Mobley and J. P. Guthrie, J. Comput.-Aided Mol. Des. 2014, 28, 711–720, doi:10.1007/s10822-014-9747-x) gives +4.53 kJ/mol for the same step. Derivation: docs/experimental_reaction_free_energies.md.

## Path and orbitals

- IRC frames: 342; reaction coordinate s from −7.65 to 9.40 bohr·amu½ (TS at s = 0).
- Path quality: bond-changing region IRC frames 15–327, median step there 0.050 bohr·amu½; steps longer than 2 × that median: none.
- Orbitals: IBOs (IAO/IBO localization, occupied valence), isovalue ±0.08 e^1/2 bohr^−3/2 (orbital amplitude); tracked frame to frame by maximum overlap with fixed phase (lowest frame-to-frame overlap of each shown orbital: lone pair on O → σ(C–O) 1.000 (IRC frames 83→84); σ(C–Br) → lone pair on Br 1.000 (IRC frames 171→172); for comparison, lowest overlap of the shown orbitals in Diels–Alder 0.714, E2 1.000, Tertiary hydride shift 1.000, Secondary hydride shift 1.000, Cyanide + acetone 1.000); canonical HOMO/LUMO optional in the viewer.

## Technical notes

- M06-2X underestimates this barrier: ΔG‡ = 91.4 kJ/mol (21.8 kcal/mol) at M06-2X-D3(0)/ma-def2-TZVP versus 97.6 kJ/mol (23.3 kcal/mol) at DLPNO-CCSD(T)/ma-def2-TZVP (6 kJ/mol lower).
- Ion–dipole wells: the reactant complex lies 6.2 kJ/mol (1.5 kcal/mol) below separated reactants on the working-level curve and 6.8 kJ/mol (1.6 kcal/mol) below at ma-def2-TZVP, and 5.4 kJ/mol (1.3 kcal/mol) below at DLPNO-CCSD(T)/ma-def2-TZVP. In water the deep double well of gas-phase ion–molecule reactions is largely washed out; what remains here is a shallow, partly artificial well (a teaching point, not a failure).
- Implicit solvent only: no explicit water molecules, so no specific hydrogen bonds to the base/nucleophile or leaving group.
- The product end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = 9.40 bohr·amu½ (IRC step 188), after the bonds had finished changing; beyond it only the separating fragments drift apart. The product complex was optimized from that last point.
- The reactant end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = −7.65 bohr·amu½ (IRC step 153), after the bonds had finished changing; beyond it only the separating fragments drift apart. The reactant complex was optimized from that last point.

## Files

- `02_irc/energies.csv`: frame, s (bohr·amu½), E (Eh, kJ/mol, kcal/mol), key distances (Å)
- `02_irc/irc_full_trj.xyz`: IRC frames, reactant → product
- `02_irc/energy_profile.png`: energy profile
- `03_orbitals/tracking_log.md`: orbital matching along the path
- `05_render/sn2_hydroxide_bromomethane.mp4`: rendered video, energy inset at DLPNO-CCSD(T)/ma-def2-TZVP (`sn2_hydroxide_bromomethane_<level>.mp4`: the same video with the other energy curves)
- `web/viewer/index.html?r=sn2_hydroxide_bromomethane_m062x`: interactive viewer (this folder's data)
- `run_log.md`: every ORCA job and rerun

Content CC-BY 4.0; code MIT. Computed with ORCA 6.1.1.
