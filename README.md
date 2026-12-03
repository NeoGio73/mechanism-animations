# Computed Mechanism Animations

Textbook organic reaction mechanisms, computed rather than drawn. For each reaction:

1. the transition state and intrinsic reaction coordinate (IRC) are computed with DFT in
   implicit solvent (ORCA 6.1.1, SMD);
2. intrinsic bond orbitals (IBOs) are computed at every frame of the path and tracked from
   frame to frame, so the orbitals that the curved arrows describe can be watched as they change;
3. the result is shown as an interactive web page, where the energy diagram is the scrubber,
   and as a rendered video;
4. each reaction has a card stating the level of theory, solvent model, barrier and known
   limitations.

## Reaction folders

Final reactions used in the paper (working level M06-2X-D3(0)/ma-def2-SVP, SMD):

- `reactions/sn2_hydroxide_bromomethane_m062x/`: SN2, hydroxide + bromomethane (water)
- `reactions/e2_ethoxide_2_bromopropane_m062x/`: E2, ethoxide + 2-bromopropane (ethanol)
- `reactions/nucadd_cyanide_acetone_m062x/`: nucleophilic addition, cyanide + acetone (water)
- `reactions/da_butadiene_ethylene_m062x/`: Diels–Alder, butadiene + ethylene (toluene)
- `reactions/hshift_2_3_dimethyl_2_butyl_m062x/`: 1,2-hydride shift, 2,3-dimethyl-2-butyl cation (dichloromethane)
- `reactions/hshift_3_methyl_2_butyl_m062x/`: 1,2-hydride shift, 3-methyl-2-butyl cation (dichloromethane)

Superseded pilot folders (B3LYP-D3(BJ) working level). No final result comes from them; the level tests and
ORCA IRC tests in the Supporting Information do:

- `reactions/sn2_hydroxide_bromomethane/` (def2-SVP; the first pilot)
- `reactions/sn2_hydroxide_bromomethane_masvp/` (ma-def2-SVP; IRC step and integrator tests)
- `reactions/e2_ethoxide_2_bromopropane/`
- `reactions/nucadd_cyanide_acetone/`
- `reactions/da_butadiene_ethylene/`
- `reactions/hshift_2_3_dimethyl_2_butyl/`
- `reactions/hshift_3_methyl_2_butyl/`

## Viewing

The site is static files only. Locally:

```
.venv\Scripts\python.exe -m http.server 8765
```

then open <http://localhost:8765/web/index.html>. On GitHub Pages, serve the repository root.

## Layout

```
pipeline/     Python package: geometry → ORCA → IRC → IBO → meshes → web / video
reactions/    one folder per reaction (inputs, TS, IRC, orbitals, meshes, render, card.md, run_log.md)
web/          landing page and the data-driven three.js viewer
docs/         pipeline instructions (docs/pipeline.md) and protocol notes
```

Large raw outputs (wavefunction files, cube files, full ORCA outputs) are archived separately
(Zenodo) rather than committed; decimated meshes, energies and inputs are in the repository.

## How to add a reaction

See [docs/pipeline.md](docs/pipeline.md).

## License and citation

Three licences, by path:

| Licence | File | Covers |
|---|---|---|
| MIT | `LICENSE` | All code: `pipeline/`, `tests/`, the viewer code in `web/` (`.html`, `.js`, `.css`), `Open viewer.bat`, and every script file (`.py`, `.sh`, `.ps1`, `.bat`) anywhere else in the repository, for example `reactions/*/00_inputs/*.py` and `docs/estimate_sp/*.py`. Not `patches/pysisyphus/`, `pipeline/true_irc2.py` or `pipeline/true_irc_prod.py`. |
| CC BY 4.0 | `LICENSE-CONTENT` | All content: everything in `reactions/` that is not a script (structures, ORCA inputs and outputs, energies, meshes, orbital data, images, videos, reaction cards, run logs), `figures/`, `docs/` (except its script files), and this README. |
| GPL-3.0-only | `patches/pysisyphus/LICENSE` | `patches/pysisyphus/`, `pipeline/true_irc2.py` and `pipeline/true_irc_prod.py`. The patches modify pysisyphus 1.0.0, which declares GPLv3 (no "or later"), and the two pipeline files subclass it and re-implement one of its methods, so they carry the same licence (each file says so in an SPDX line at its top). |

Please cite this repository (see `CITATION.cff`) and ORCA:

- F. Neese, "Software update: The ORCA program system—Version 6.0", *WIREs Comput. Mol. Sci.*
  2025, 15, e70019.
- G. Knizia, "Intrinsic Atomic Orbitals: An Unbiased Bridge between Quantum Theory and Chemical
  Concepts", *J. Chem. Theory Comput.* 2013, 9, 4834–4843 (IBOs).

Project lead: John Picione.
