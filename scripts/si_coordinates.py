"""Cartesian coordinates of every stationary point whose energy the paper reports, for the Supporting Information
(J. Picione, 2026-12-04).

Every geometry, charge, multiplicity, solvent, imaginary frequency and energy is read from the final ORCA output of
the structure; nothing is typed by hand. A job that did not end normally stops the script.

Usage:  python scripts/si_coordinates.py <output.md>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RX = ROOT / "reactions"

# (paper section heading, [(name used in the paper, reaction folder, output relative to it, note or "")])
SN2, E2, DA = "sn2_hydroxide_bromomethane_m062x", "e2_ethoxide_2_bromopropane_m062x", "da_butadiene_ethylene_m062x"
CN, T, S = "nucadd_cyanide_acetone_m062x", "hshift_2_3_dimethyl_2_butyl_m062x", "hshift_3_methyl_2_butyl_m062x"
SECTIONS = [
    ("SN2: hydroxide and bromomethane", [
        ("Hydroxide", SN2, "01_ts/fragments/hydroxide/hydroxide.out", ""),
        ("Bromomethane", SN2, "01_ts/fragments/bromomethane/bromomethane.out", ""),
        ("Reactant complex", SN2, "02_irc/true_irc/end_check_all/backward/opt.out", "the minimum the path reaches"),
        ("Transition state", SN2, "01_stationary/ts/ts.out", ""),
        ("Product complex", SN2, "01_stationary/product_complex/product_complex.out", ""),
        ("Methanol", SN2, "01_ts/fragments/methanol/methanol.out", ""),
        ("Bromide", SN2, "01_ts/fragments/bromide/bromide.out", ""),
    ]),
    ("E2: ethoxide and 2-bromopropane", [
        ("Ethoxide", E2, "01_ts/fragments/ethoxide/ethoxide.out", ""),
        ("2-Bromopropane", E2, "01_ts/fragments/2-bromopropane/2-bromopropane.out", ""),
        ("Reactant complex", E2, "02_irc/true_irc/end_check/backward/opt.out", "the minimum the path reaches"),
        ("Transition state", E2, "01_stationary/ts/ts.out", ""),
        ("Product complex", E2, "02_irc/true_irc/end_check/forward/opt.out", "the minimum the path reaches"),
        ("Propene", E2, "01_ts/fragments/propene/propene.out", ""),
        ("Ethanol (gauche)", E2, "01_ts/fragments/ethanol/ethanol.out", ""),
        ("Bromide", E2, "01_ts/fragments/bromide/bromide.out", ""),
    ]),
    ("Diels–Alder: butadiene and ethylene", [
        ("s-trans-Butadiene", DA, "01_ts/fragments/butadiene_s-trans/butadiene_s-trans.out", ""),
        ("gauche-Butadiene", DA, "01_ts/fragments/butadiene_s-cis/butadiene_s-cis.out", ""),
        ("Planar s-cis-butadiene", DA, "01_ts/fragments/butadiene_s-cis/planar/planar.out",
         "C=C–C=C held at 0°; Note S5"),
        ("Ethylene", DA, "01_ts/fragments/ethylene/ethylene.out", ""),
        ("Reactant complex", DA, "02_irc/true_irc/end_check_all/backward/opt_tight.out", "the minimum the path reaches"),
        ("Reactant complex, achiral C~s~ structure", DA, "02_irc/true_irc/end_check_all/backward/opt.out", "Note S5"),
        ("Transition state", DA, "01_stationary/ts/ts.out", ""),
        ("Product complex (cyclohexene, boat form at the path end)", DA,
         "01_stationary/product_complex/product_complex.out", ""),
        ("Cyclohexene (half-chair)", DA, "01_ts/fragments/cyclohexene/cyclohexene.out", ""),
        ("Cyclohexene, boat", DA, "01_ts/fragments/cyclohexene/boat/boat.out",
         "Note S5; separate optimization of the same minimum as the product complex"),
        ("s-trans-Butadiene, gas phase", DA, "03_gas_phase/opt/butadiene_s-trans/butadiene_s-trans.out", ""),
        ("gauche-Butadiene, gas phase", DA, "03_gas_phase/opt/butadiene_gauche/butadiene_gauche.out", ""),
        ("Planar s-cis-butadiene, gas phase", DA, "03_gas_phase/opt/butadiene_planar/butadiene_planar.out",
         "C=C–C=C held at 0°; Note S5"),
        ("Ethylene, gas phase", DA, "03_gas_phase/opt/ethylene/ethylene.out", ""),
        ("Transition state, gas phase", DA, "03_gas_phase/opt/ts/ts.out", ""),
    ]),
    ("Nucleophilic addition: cyanide and acetone", [
        ("Cyanide", CN, "01_ts/fragments/cyanide/cyanide.out", ""),
        ("Acetone", CN, "01_ts/fragments/acetone/acetone_min.out", ""),
        ("Acetone, C~2v~ structure", CN, "01_ts/fragments/acetone/c2v/acetone_c2v.out",
         "methyl torsions held at 0°; Note S5"),
        ("Reactant complex", CN, "01_stationary/reactant_complex/reactant_complex.out", ""),
        ("Reactant complex, achiral C~s~ structure", CN, "02_irc/true_irc/end_check/backward/opt.out", "Note S5"),
        ("Transition state", CN, "01_stationary/ts/ts.out", ""),
        ("Product complex", CN, "01_stationary/product_complex/product_complex.out", ""),
        ("Acetone cyanohydrin alkoxide", CN,
         "01_ts/fragments/acetone_cyanohydrin_alkoxide/acetone_cyanohydrin_alkoxide.out", ""),
    ]),
    ("Degenerate 1,2-hydride shift in the 2,3-dimethyl-2-butyl cation", [
        ("2,3-Dimethyl-2-butyl cation (energy zero)", T, "01_ts/fragments/dimethylbutyl_cation/dimethylbutyl_cation.out", ""),
        ("Open cation at both ends of the path", T, "01_stationary/open_cation/open_cation.out", ""),
        ("Transition state", T, "01_stationary/ts/ts.out", ""),
        ("Bridged ion", T, "01_stationary/bridged/bridged.out", ""),
    ]),
    ("The secondary cation: 3-methyl-2-butyl to 2-methyl-2-butyl", [
        ("3-Methyl-2-butyl cation, anti form (energy zero)", S, "01_stationary/secondary_anti/secondary_anti.out", ""),
        ("3-Methyl-2-butyl cation, eclipsed form (start of the path)", S, "02_irc/true_irc/end_check/backward/opt.out", ""),
        ("Transition state", S, "01_stationary/ts/ts.out", ""),
        ("2-Methyl-2-butyl cation (end of the path)", S, "02_irc/true_irc/end_check/forward/opt.out", ""),
        ("Rotation transition state of the anti form", S, "01_stationary/ts_anti_rotation/ts/ts.out", ""),
        ("Methyl-rotation saddle point near the anti form", S, "01_stationary/ts_methyl_shift/ts/ts.out", "Note S12"),
    ]),
]


def explicit_water_section():
    """Table S4: the arrangement kept for each species and each n, from explicit_water.json."""
    ew = json.loads((RX / CN / "04_explicit_water/explicit_water.json").read_text(encoding="utf-8"))
    names = {"cyanide": "Cyanide", "ts": "Transition state", "alkoxide": "Alkoxide"}
    rows = []
    for n in (1, 2, 3):
        for sp in ("cyanide", "ts", "alkoxide"):
            kept = ew["kept"][f"{sp}_w{n}"]
            o = ew["opt"][kept]
            arr = kept.rsplit("_", 1)[1]
            rows.append((f"{names[sp]}·(H~2~O)~{n}~, arrangement {arr}", CN, f"{o['dir']}/{o['job']}.out", ""))
    return ("Cyanide addition with explicit water molecules (Table S4)", rows)


SOLV = {"WATER": "water", "ETHANOL": "ethanol", "TOLUENE": "toluene", "DICHLOROMETHANE": "dichloromethane"}


def read_out(path: Path) -> dict:
    t = path.read_text(errors="replace")
    if "ORCA TERMINATED NORMALLY" not in t:
        raise SystemExit(f"{path.relative_to(ROOT).as_posix()}: did not end normally")
    blocks = re.findall(r"CARTESIAN COORDINATES \(ANGSTROEM\)\n-+\n(.*?)\n\s*\n", t, re.S)
    if not blocks:
        raise SystemExit(f"{path.relative_to(ROOT).as_posix()}: no coordinates")
    atoms = []
    for ln in blocks[-1].strip().splitlines():
        el, x, y, z = ln.split()[:4]
        atoms.append((el, float(x), float(y), float(z)))
    charge = int(re.findall(r"Total Charge\s+Charge\s+\.+\s+(-?\d+)", t)[-1])
    mult = int(re.findall(r"Multiplicity\s+Mult\s+\.+\s+(\d+)", t)[-1])
    inp = "\n".join(re.findall(r"^\|\s*\d+>\s?(.*)$", t, re.M))
    m = re.search(r'SMDsolvent\s+"([^"]+)"', inp, re.I)
    solvent = f"SMD ({SOLV.get(m.group(1).upper(), m.group(1).lower())})" if m else "gas phase"
    energy = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)[-1]
    freq_blocks = t.split("VIBRATIONAL FREQUENCIES")
    if len(freq_blocks) > 1:
        last = freq_blocks[-1].split("NORMAL MODES")[0]
        imag = [float(v) for v in re.findall(r"^\s*\d+:\s+(-\d+\.\d+) cm\*\*-1\s+\*\*\*imaginary mode\*\*\*", last, re.M)]
        freq = True
    else:
        imag, freq = [], False
    return {"atoms": atoms, "charge": charge, "mult": mult, "solvent": solvent, "energy": energy,
            "imag": imag, "freq": freq}


def fmt_charge(q: int) -> str:
    return "0" if q == 0 else (f"+{q}" if q > 0 else f"−{abs(q)}")


def main(out_path: str) -> None:
    sections = SECTIONS + [explicit_water_section()]
    L = ["Cartesian coordinates (Å) of every stationary point whose energy the paper reports, at the working level, "
         "M06-2X-D3(0)/ma-def2-SVP; geometries at other levels (Table S1, Note S3) are in the raw-output record.", ""]
    summary = []
    for title, rows in sections:
        L += [f"#### {title}", ""]
        for name, rx, rel, note in rows:
            d = read_out(RX / rx / rel)
            n_im = len(d["imag"])
            if not d["freq"] and len(d["atoms"]) == 1:
                fq = "single atom, no frequency calculation"
            elif n_im == 0:
                fq = "no imaginary frequency"
            else:
                vals = ", ".join(f"{abs(v):.1f}i" for v in d["imag"])
                fq = f"{n_im} imaginary frequenc{'y' if n_im == 1 else 'ies'} ({vals} cm⁻¹)"
            label = f"**{name}**" + (f" ({note})" if note else "")
            L += [label, "",
                  f"Charge {fmt_charge(d['charge'])}, multiplicity {d['mult']}; {d['solvent']}; {fq}; "
                  f"E = {d['energy'].replace('-', '−')} Eh; {len(d['atoms'])} atom{'' if len(d['atoms']) == 1 else 's'}.", "",
                  "```"]
            L += [f"{el:<2s} {x:12.6f} {y:12.6f} {z:12.6f}" for el, x, y, z in d["atoms"]]
            L += ["```", ""]
            summary.append((title, name, len(d["atoms"]), d["imag"], d["solvent"], d["charge"], d["mult"]))
    Path(out_path).write_text("\n".join(L), encoding="utf-8")
    for s in summary:
        print(" | ".join(str(x) for x in s))
    print(f"{len(summary)} structures written to {Path(out_path).name}")


if __name__ == "__main__":
    main(sys.argv[1])
