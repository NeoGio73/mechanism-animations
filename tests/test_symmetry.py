"""Symmetry numbers and mirror images in the free energies (J. Picione, 2026-12-01; pipeline/symmetry.py).

One test for each kind of correction, each checked twice: from the geometry (pipeline.symmetry.analyse) and in the
barrier table the pipeline writes (01_ts/diagnostics.json), against the same quantity rebuilt here from ORCA's own
free energies without any correction.
1. Symmetry number: bromomethane (SN2) is C3v, σ = 3, where ORCA used 1. Its G rises by RT ln 3; ΔG‡ from separated
   reactants and ΔrG fall by RT ln 3 = 2.72 kJ/mol; the barrier from the reactant complex does not change.
2. Chiral transition state: the E2 TS has no mirror image within 0.1 Å; ethoxide and 2-bromopropane are achiral.
   ΔG‡ from separated reactants falls by RT ln 2 = 1.72 kJ/mol. The E2 reactant complex is chiral too, so the barrier
   from the complex does not change.
3. Chiral minimum: gauche ethanol (C1, chiral) gets −RT ln 2, so the E2 ΔrG falls by 1.72 kJ/mol; the cyanide
   reactant complex (chiral) gets −RT ln 2 while its TS (Cs) does not, so the barrier from the complex rises by
   1.72 kJ/mol; gauche butadiene (C2 and chiral, ORCA: C1) comes out unchanged.
4. No change where every structure is chiral with σ = 1: the tertiary hydride shift's table equals ORCA's.
5. The settings files agree with a fresh analysis of the geometries (SN2 and E2).
6. Acetone is treated as C2v by decision (J. Picione, 2026-12-02): sigma 2, no mirror-image factor, although the
   analysis finds a chiral C2 minimum; both are recorded in the settings file.
7. The cyanide and Diels-Alder reactant complexes count as one structure each by decision (J. Picione, 2026-12-02):
   the barrier between their mirror images lies below RT.
Run: .venv/Scripts/python.exe -X utf8 tests/test_symmetry.py
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline import symmetry as sy  # noqa: E402
from pipeline.steps import STD_STATE_KJ, Reaction, end_out, frag_out, ts_out  # noqa: E402

EH = 2625.499639
RT = 8.314462618e-3 * 298.15
RX = ROOT / "reactions"


def orca_rows(name: str) -> dict:
    """Working-level ΔG‡ (separated, complex) and ΔrG from ORCA's free energies alone (no symmetry correction)."""
    R = RX / name
    rx = Reaction.load(R)
    frag = json.loads((R / "01_ts/fragments.json").read_text(encoding="utf-8"))
    tsj = json.loads((R / "01_ts/ts.json").read_text(encoding="utf-8"))
    ep = json.loads((R / "02_irc/endpoints.json").read_text(encoding="utf-8"))
    ref = json.loads((R / "01_ts/diagnostics.json").read_text(encoding="utf-8"))["reference_species"]
    G = {n: v["G_eh"] for n, v in frag.items()}
    G.update(ts=tsj["G_eh"], rc=ep["reactant_complex"]["G_eh"])
    reac, prod = ref["reactants"], ref["products"]
    sep = sum(G[n] for n in reac)
    return {"sep": (G["ts"] - sep) * EH - STD_STATE_KJ * (len(reac) - 1),
            "cx": (G["ts"] - G["rc"]) * EH,
            "rxn": (sum(G[n] for n in prod) - sep) * EH - STD_STATE_KJ * (len(reac) - len(prod)),
            "rx": rx, "frag": frag, "ep": ep}


def table(name: str) -> dict:
    d = json.loads((RX / name / "01_ts/diagnostics.json").read_text(encoding="utf-8"))
    r = next(x for x in d["rows"] if x["level"].endswith("(working)"))
    return {"sep": r["dG_TS_vs_separated_1M_kJ"], "cx": r["dG_TS_vs_complex_kJ"], "rxn": r["dG_reaction_1M_kJ"]}


def close(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(a - b) < tol


def test_symmetry_number() -> None:
    n = "sn2_hydroxide_bromomethane_m062x"
    R = RX / n
    g = sy.hess_geometry(R / "01_ts/fragments/bromomethane/bromomethane.hess")
    a = sy.analyse(g)
    assert a["sigma"] == 3 and "C3" in a["proper"] and not a["chiral"], a
    e = sy.entry(R, "01_ts/fragments/bromomethane/bromomethane.out")
    assert (e["orca_sigma"], e["sigma"], e["chiral"]) == (1, 3, False), e
    assert close(sy.correction_kj(R, "01_ts/fragments/bromomethane/bromomethane.out"), RT * math.log(3))
    o, t = orca_rows(n), table(n)
    assert close(t["sep"], o["sep"] - RT * math.log(3)), (t["sep"], o["sep"])
    assert close(t["rxn"], o["rxn"] - RT * math.log(3)), (t["rxn"], o["rxn"])
    assert close(t["cx"], o["cx"]), (t["cx"], o["cx"])
    print(f"1. symmetry number: bromomethane σ = {a['sigma']} (ORCA {e['orca_sigma']}); ΔG‡ {o['sep']:.2f} → {t['sep']:.2f}, "
          f"ΔrG {o['rxn']:.2f} → {t['rxn']:.2f} kJ/mol, from the complex {t['cx']:.2f} unchanged")


def test_chiral_ts() -> None:
    n = "e2_ethoxide_2_bromopropane_m062x"
    R = RX / n
    o = orca_rows(n)
    g = sy.hess_geometry(R / (ts_out(o["rx"])[:-4] + ".hess"))
    d = sy.mirror_distance(g)
    assert d > 0.2, d
    for sp in ("ethoxide", "2-bromopropane"):
        e = sy.entry(R, frag_out(sp, o["frag"]))
        assert not e["chiral"] and e["mirror_distance_A"] < 0.01, (sp, e)
    assert close(sy.correction_kj(R, ts_out(o["rx"])), -RT * math.log(2))
    rc = sy.entry(R, end_out(o["ep"], "reactant_complex"))
    assert rc["chiral"], rc
    t = table(n)
    assert close(t["sep"], o["sep"] - RT * math.log(2)), (t["sep"], o["sep"])
    assert close(t["cx"], o["cx"]), (t["cx"], o["cx"])
    print(f"2. chiral TS: E2 TS mirror image {d:.2f} Å away; ΔG‡ {o['sep']:.2f} → {t['sep']:.2f} kJ/mol; from the "
          f"(chiral) complex {t['cx']:.2f} unchanged")


def test_chiral_minimum() -> None:
    n = "e2_ethoxide_2_bromopropane_m062x"
    R = RX / n
    o, t = orca_rows(n), table(n)
    e = sy.entry(R, frag_out("ethanol", o["frag"]))
    assert e["chiral"] and e["sigma"] == 1 and close(sy.correction_from(e), -RT * math.log(2)), e
    # products propene + ethanol + bromide: only ethanol is chiral; reactants achiral, so ΔrG falls by RT ln 2
    assert close(t["rxn"], o["rxn"] - RT * math.log(2)), (t["rxn"], o["rxn"])
    n2 = "nucadd_cyanide_acetone_m062x"
    o2, t2 = orca_rows(n2), table(n2)
    # reactant complex: chiral geometry, counted as one structure by decision since 2026-12-02 (test 7)
    assert not sy.entry(RX / n2, end_out(o2["ep"], "reactant_complex"))["chiral"]
    assert not sy.entry(RX / n2, ts_out(o2["rx"]))["chiral"]
    assert close(t2["cx"], o2["cx"]), (t2["cx"], o2["cx"])
    # acetone is treated as C2v since 2026-12-02 (test 6): +RT ln 2 on the reactant side
    assert close(t2["sep"], o2["sep"] - RT * math.log(2)) and close(t2["rxn"], o2["rxn"] - RT * math.log(2))
    n3 = "da_butadiene_ethylene_m062x"
    o3 = orca_rows(n3)
    e3 = sy.entry(RX / n3, frag_out("butadiene_s-cis", o3["frag"]))
    assert (e3["sigma"], e3["orca_sigma"], e3["chiral"]) == (2, 1, True) and close(sy.correction_from(e3), 0.0), e3
    print(f"3. chiral minimum: E2 ΔrG {o['rxn']:.2f} → {t['rxn']:.2f}; cyanide barrier from the complex "
          f"{o2['cx']:.2f} → {t2['cx']:.2f} kJ/mol; gauche butadiene (C2, chiral) unchanged")


def test_all_chiral_cancels() -> None:
    n = "hshift_2_3_dimethyl_2_butyl_m062x"
    o, t = orca_rows(n), table(n)
    for k in ("sep", "cx", "rxn"):
        assert close(t[k], o[k]), (k, t[k], o[k])
    print(f"4. tertiary hydride shift unchanged: ΔG‡ {t['sep']:.2f}, from the open cation {t['cx']:.2f} kJ/mol")


def test_acetone_c2v() -> None:
    """J. Picione, 2026-12-02: acetone treated as C2v (sigma 2, no mirror-image factor) although the geometric
    analysis finds a chiral C2 minimum; the decision is recorded next to the analysis in symmetry.toml."""
    R = RX / "nucadd_cyanide_acetone_m062x"
    e = sy.entry(R, "01_ts/fragments/acetone/acetone_min.out")
    assert (e["sigma"], e["chiral"], e["analysis_sigma"], e["analysis_chiral"]) == (2, False, 2, True), e
    assert close(sy.correction_from(e), RT * math.log(2))
    print(f"6. acetone C2v: sigma 2, not chiral (analysis: C2, chiral); +{sy.correction_from(e):.2f} kJ/mol on its G")


def test_complexes_one_structure() -> None:
    """J. Picione, 2026-12-02: the cyanide and Diels-Alder reactant complexes are chiral geometrically, but their mirror
    images lie below RT apart, so each counts as one structure; the barrier from the complex equals ORCA's again."""
    for n in ("nucadd_cyanide_acetone_m062x", "da_butadiene_ethylene_m062x"):
        o, t = orca_rows(n), table(n)
        e = sy.entry(RX / n, end_out(o["ep"], "reactant_complex"))
        assert e["analysis_chiral"] and not e["chiral"] and e["mirror_distance_A"] > 0.2, e
        assert close(sy.correction_from(e), 0.0)
        assert close(t["cx"], o["cx"]), (n, t["cx"], o["cx"])
    print("7. cyanide and Diels-Alder reactant complexes: one structure each; barriers from the complex as ORCA's")


def test_settings_agree() -> None:
    for n in ("sn2_hydroxide_bromomethane_m062x", "e2_ethoxide_2_bromopropane_m062x"):
        bad = sy.check(RX / n)
        assert not bad, bad
    print("5. settings files agree with a fresh analysis (SN2, E2)")


if __name__ == "__main__":
    test_symmetry_number()
    test_chiral_ts()
    test_chiral_minimum()
    test_all_chiral_cancels()
    test_acetone_c2v()
    test_complexes_one_structure()
    test_settings_agree()
    print("all passed")
