# IboView localization, Diels–Alder frames 187–190 (J. Picione, 2026-12-01)

`iboview_da_f187-190_2026-12-01.log` is IboView's own output (IboView v20211019-RevA), run by J. Picione on
1 December 2026 through its localization dialog. Input: four molden files, `da_f187.molden.input` to
`da_f190.molden.input`, converted with `orca_2mkl` from the working-level wavefunctions of frames 187–190 of the
Diels–Alder path (`reactions/da_butadiene_ethylene_m062x/03_orbitals/frames/f187` … `f190`, `f.gbw`;
s = +0.40, +0.45, +0.50, +0.55 bohr·amu½). The log is kept unchanged (565 lines, CRLF; SHA-256
081e39a9c5774e8a4488171e22eab736e763c5ce5c5a2198036493aef8576609).

What the log shows:
- Settings: IAO/2014, Löwdin orthogonalization, localization functional L = Σ (i|P_A|i)^4 (exponent 4), random
  perturbation 18.00° of the input vectors, occupied orbitals only.
- L = 1.685284, 1.685236, 1.685204 and 1.685186 at frames 187, 188, 189 and 190.
- The three π orbitals (21–23) are centred on C1, C3 and C5 at frames 187 and 190 and on C4, C2 and C6 at frames
  188 and 189, so IboView's own localization gives one set at the first and fourth frames and the mirror-image
  set at the second and third. Each central atom carries 0.967–1.035 electrons, each of its two neighbours
  0.351–0.560.

ORCA's IBOs, the ones the viewer and videos use, switch between the two mirror-image sets once in this stretch,
between frames 188 and 189 (`docs/si_corrections.md`, Diels–Alder orbital localization;
`reactions/da_butadiene_ethylene_m062x/03_orbitals/mirror_continuity.json`). The full IboView side test, with the
pictures, is outside the repository (`IboView_test\REPORT.md` on the project computer).
