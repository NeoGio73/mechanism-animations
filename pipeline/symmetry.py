"""Rotational symmetry number and chirality of a structure from its coordinates (J. Picione, 2026-12-01).

Why: ORCA's point-group detection can miss symmetry that the optimized geometry has (bromomethane is C3v within
0.0002 Å but ORCA printed "Cs, Symmetry Number: 1"), and it says nothing about mirror-image transition states.
Convention (A. Fernández-Ramos, B. A. Ellingson, R. Meana-Pañeda, J. M. C. Marques and D. G. Truhlar, Theor. Chem.
Acc. 2007, 118, 813–826): the rotational partition function uses the symmetry number σ, the number of proper
rotations (identity included) that map the structure onto itself; a chiral structure (no mirror plane, no improper
axis) exists as two mirror images of equal free energy, which are counted separately.

Method (extends the C2 test of pipeline/gas_conf.c2_check to every axis and order): centre on the centre of mass;
candidate axes are the principal axes, the directions to each atom, to the midpoint of each pair of like atoms, the
pair differences and the normals of each pair of like-atom directions; for each axis, rotations by 360°/n
(n = 2…8) and rotation-reflections S_n (n = 1 mirror plane, 2 inversion, 3…8) are applied, atoms of each element
are matched to their nearest images (Hungarian assignment), and the operation is accepted when the all-atom RMSD is
below `tol` (default 0.01 Å; geometries optimized to ORCA's thresholds reproduce true symmetry within ~0.003 Å).
The accepted proper rotations are closed into a group; σ is its order. Linear molecules: σ = 2 with a centre of
inversion, else 1. Reading only: no ORCA job.

The rule applied to every free energy (J. Picione, 2026-12-01): starting from ORCA's free energy of a species,
    G = G(ORCA) + RT ln(σ / σ_ORCA) − RT ln 2 × [chiral],
σ_ORCA being the symmetry number ORCA printed and used. A chiral C2 structure that ORCA labelled C1 (σ = 2, chiral)
therefore comes out unchanged: the mirror pair counts as one structure with σ = 1, which is what ORCA used.
"Chiral" (J. Picione, 2026-12-01): the mirror image of the structure cannot be laid onto it within CHIRAL_CUT_A =
0.1 Å (all-atom RMSD, best proper rotation and atom matching; `mirror_distance`). Below 0.1 Å the two mirror images
are closer than the thermal motion of the soft modes, so they are one well, not two. Outside the cyanide
explicit-water test every species lies below 0.01 Å or above 0.2 Å, so no main-table value depends on the cut.

Settings: each reaction's 00_inputs/symmetry.toml lists every frequency output of the reaction folder (attempt folders
left out) with ORCA's point group and σ kept alongside the values used (`python -m pipeline.symmetry write
<reaction folder>` writes it from the geometries; `check` compares it with a fresh analysis). `correction_kj` gives
the G correction of one output at temperature T; every module that turns ORCA free energies into reported values
calls it (steps.diagnostics_table and reference_names, results_summary, own_barrier, unimolecular_zero,
explicit_water, br_radius_check, the SN2 solvation analysis). The gas-phase Diels–Alder fit (gas_conf.py) keeps its
own explicit symmetry numbers, which give the same result.
"""
from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

from .geometry import Geometry, read_xyz_frames

NMAX = 8
TOL_A = 0.01                 # a symmetry operation is accepted within this all-atom RMSD
CHIRAL_CUT_A = 0.1           # mirror distance above which a structure counts as chiral (J. Picione, 2026-12-01)
REFERENCE = ("A. Fernández-Ramos, B. A. Ellingson, R. Meana-Pañeda, J. M. C. Marques and D. G. Truhlar, "
             "Theor. Chem. Acc. 2007, 118, 813–826")


def RT_LN(T: float) -> float:
    """RT in kJ/mol."""
    return 8.314462618e-3 * T


def _centred(g: Geometry) -> np.ndarray:
    X = np.asarray(g.coords, float)
    m = g.masses()
    return X - (m[:, None] * X).sum(0) / m.sum()


def _rmsd_after(X: np.ndarray, sym: np.ndarray, M: np.ndarray) -> float:
    """All-atom RMSD between X and X transformed by the 3×3 matrix M, atoms of each element matched freely."""
    Y = X @ M.T
    tot = 0.0
    for s in np.unique(sym):
        idx = np.where(sym == s)[0]
        C = ((X[idx][:, None, :] - Y[idx][None, :, :]) ** 2).sum(-1)
        r, c = linear_sum_assignment(C)
        tot += C[r, c].sum()
    return float(np.sqrt(tot / len(X)))


def _rot(u: np.ndarray, ang: float) -> np.ndarray:
    u = u / np.linalg.norm(u)
    K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K


def _axes(X: np.ndarray, sym: np.ndarray, m: np.ndarray) -> list[np.ndarray]:
    I = sum(mi * (np.dot(r, r) * np.eye(3) - np.outer(r, r)) for mi, r in zip(m, X))
    cand = [v for v in np.linalg.eigh(I)[1].T]
    cand += [x for x in X]
    for i, j in itertools.combinations(range(len(X)), 2):
        if sym[i] == sym[j]:
            cand += [(X[i] + X[j]) / 2, X[i] - X[j], np.cross(X[i], X[j])]
    out: list[np.ndarray] = []
    for v in cand:
        n = np.linalg.norm(v)
        if n < 1e-3:
            continue
        u = v / n
        if all(abs(np.dot(u, w)) < 0.99999 for w in out):
            out.append(u)
    return out


def _close(mats: list[np.ndarray], X: np.ndarray, sym: np.ndarray, tol: float) -> list[np.ndarray]:
    grp = [np.eye(3)]
    same = lambda A, B: np.abs(A - B).max() < 1e-3
    add = [M for M in mats]
    while add:
        M = add.pop()
        if any(same(M, G) for G in grp):
            continue
        if _rmsd_after(X, sym, M) > tol:            # a product of near-symmetries that is not one: not added
            continue
        grp.append(M)
        add += [M @ G for G in grp] + [G @ M for G in grp]
        if len(grp) > 120:
            raise RuntimeError("symmetry group did not close (tolerance too loose?)")
    return grp


def analyse(g: Geometry, tol: float = 0.01) -> dict:
    """σ, chirality and the best near-misses (RMSD between tol and 0.1 Å) of one structure."""
    X = _centred(g)
    sym = np.array(g.symbols)
    m = g.masses()
    n_at = len(X)
    if n_at == 1:
        return {"sigma": 1, "chiral": False, "linear": False, "atom": True, "proper": [], "improper": [],
                "improper_best_rmsd_A": 0.0, "near": []}
    sv = np.linalg.svd(X, compute_uv=False)
    if sv[1] < 1e-3 * max(sv[0], 1e-9):            # linear
        inv = _rmsd_after(X, sym, -np.eye(3))
        return {"sigma": 2 if inv < tol else 1, "chiral": False, "linear": True, "atom": False,
                "proper": [], "improper": ["σ (any plane containing the axis)"] + (["i"] if inv < tol else []),
                "improper_best_rmsd_A": 0.0, "near": []}
    proper, improper, near = [], [], []
    best_improper = np.inf                           # closest improper operation at any distance (mirror distance)
    for u in _axes(X, sym, m):
        for n in range(2, NMAX + 1):
            R = _rot(u, 2 * np.pi / n)
            r = _rmsd_after(X, sym, R)
            (proper if r < tol else near if r < 0.1 else []).append({"op": f"C{n}", "axis": u, "rmsd_A": r, "M": R})
        P = np.eye(3) - 2 * np.outer(u, u)               # reflection through the plane normal to u
        for n in range(1, NMAX + 1):
            S = _rot(u, 2 * np.pi / n) @ P if n > 1 else P
            r = _rmsd_after(X, sym, S)
            best_improper = min(best_improper, r)
            op = "σ" if n == 1 else "i" if n == 2 else f"S{n}"
            (improper if r < tol else near if r < 0.1 else []).append({"op": op, "axis": u, "rmsd_A": r, "M": S})
    grp = _close([p["M"] for p in proper], X, sym, tol)
    near = sorted(near, key=lambda d: d["rmsd_A"])
    seen, near_out = set(), []
    for d in near:                                   # one line per operation type
        if d["op"] not in seen:
            seen.add(d["op"])
            near_out.append({"op": d["op"], "rmsd_A": d["rmsd_A"]})
    return {"sigma": len(grp), "chiral": not improper, "linear": False, "atom": False,
            "proper": sorted({p["op"] for p in proper}),
            "proper_max_rmsd_A": max((p["rmsd_A"] for p in proper), default=None),
            "improper": sorted({p["op"] for p in improper}),
            "improper_best_rmsd_A": float(best_improper),
            "near": near_out[:4]}


def mirror_rmsd(g: Geometry, starts: int = 200, seed: int = 0) -> float:
    """Independent chirality check: smallest all-atom RMSD of the mirror image laid onto the structure by proper
    rotations only, atoms of each element matched freely, iterated from `starts` random orientations."""
    from scipy.spatial.transform import Rotation
    X = _centred(g)
    sym = np.array(g.symbols)
    Mi = X * np.array([1.0, 1.0, -1.0])
    rng = np.random.default_rng(seed)
    best = np.inf
    for R0 in [np.eye(3)] + [Rotation.random(random_state=rng).as_matrix() for _ in range(starts)]:
        B = Mi @ R0
        for _ in range(40):
            P = np.arange(len(X))
            for s in np.unique(sym):
                idx = np.where(sym == s)[0]
                C = ((X[idx][:, None] - B[idx][None]) ** 2).sum(-1)
                r, c = linear_sum_assignment(C)
                P[idx[r]] = idx[c]
            u, _, vt = np.linalg.svd(Mi[P].T @ X)
            d = np.sign(np.linalg.det(u @ vt))
            R = u @ np.diag([1, 1, d]) @ vt
            B2 = Mi @ R
            if np.allclose(B2, B, atol=1e-10):
                break
            B = B2
        best = min(best, float(np.sqrt(((X - B[P]) ** 2).sum(1).mean())))
    return best


def analyse_file(path: Path, tol: float = 0.01) -> dict:
    return analyse(read_xyz_frames(Path(path))[-1], tol)


# ---------------------------------------------------------------- per-reaction settings and the correction
SETTINGS = "00_inputs/symmetry.toml"
NOTES = {   # hand-written notes kept in the settings file (J. Picione, 2026-12-01)
    ("hshift_2_3_dimethyl_2_butyl_m062x", "01_stationary/ts/ts.out"):
        "Nearest C2 axis 0.048 Å (all-atom RMSD), above the 0.01 Å tolerance: sigma = 1 (J. Picione, 2026-12-01). "
        "The C2 structure is the bridged minimum itself, 0.010 kJ/mol below this TS, so the departure from C2 is what "
        "makes this a separate stationary point, not noise.",
}


OVERRIDES = {   # decisions that replace the geometric verdict; the analysis values stay in the file for the record
    ("nucadd_cyanide_acetone_m062x", "01_ts/fragments/acetone/acetone_min.out"): {
        "sigma": 2, "chiral": False,
        "note": "J. Picione, 2026-12-02: acetone is treated as C2v (sigma 2, no mirror-image factor). The minimum is "
                "a C2 structure with both methyls turned about 12 deg the same way, but the C2v methyl-rotation saddle "
                "between its two mirror images lies far below RT, so they are one molecule (B3LYP pilot: 0.17 kJ/mol, "
                "76.8i cm-1; working level, C2v-held job 01_ts/fragments/acetone/c2v of 2026-12-02: 0.19 kJ/mol in E, "
                "93.1i cm-1, the same stationary point as the first optimization acetone.out)."},
    ("nucadd_cyanide_acetone_m062x", "01_stationary/reactant_complex/reactant_complex.out"): {
        "chiral": False,
        "note": "J. Picione, 2026-12-02: the reactant complex counts as one structure, no mirror-image factor (as acetone). "
                "Its two mirror images are separated by at most about 0.9 kJ/mol in E, below RT (2.48 kJ/mol at 298.15 "
                "K): the Cs structure 02_irc/true_irc/end_check/backward/opt (68.0i and 31.8i cm-1) lies 0.92 kJ/mol "
                "above this complex in E."},
    ("da_butadiene_ethylene_m062x", "01_ts/fragments/butadiene_s-cis/butadiene_s-cis.out"): {
        "sigma": 2, "chiral": False,
        "note": "J. Picione, 2026-12-03: gauche butadiene counts as one structure (sigma 2, no mirror-image factor), as "
                "acetone. Its mirror images interconvert through the planar s-cis saddle (C2v, 123.3i cm-1), 1.80 kJ/mol "
                "above it in E in SMD toluene (01_ts/fragments/butadiene_s-cis/planar, 2026-12-02), below RT at 298 K "
                "(2.48 kJ/mol)."},
    ("da_butadiene_ethylene_m062x", "03_gas_phase/opt/butadiene_gauche/butadiene_gauche.out"): {
        "sigma": 2, "chiral": False,
        "note": "J. Picione, 2026-12-03: gauche butadiene counts as one structure in the gas phase as well (sigma 2, no "
                "mirror-image factor in the conformer mixture of pipeline/gas_conf.py). The gas-phase planar s-cis saddle "
                "(03_gas_phase/opt/butadiene_planar, C=C-C=C held at 0 deg, 137.2i cm-1, 2026-12-03) lies 2.19 kJ/mol "
                "above it in E (3.30 kJ/mol in G at 298 K), below RT at 760 K (6.32 kJ/mol), his condition."},
    ("da_butadiene_ethylene_m062x", "02_irc/true_irc/end_check_all/backward/opt_tight.out"): {
        "chiral": False,
        "note": "J. Picione, 2026-12-02: the reactant complex counts as one structure, no mirror-image factor (as acetone). "
                "Its two mirror images are separated by 0.63 kJ/mol in E, below RT (2.48 kJ/mol at 298.15 K): the Cs "
                "structure 02_irc/true_irc/end_check_all/backward/opt (one imaginary frequency, 92.7i cm-1) lies 0.63 "
                "kJ/mol above it in E."},
}


def hess_geometry(h: Path) -> Geometry:
    """The geometry of a frequency job (the $atoms block of its .hess file, bohr → Å)."""
    L = Path(h).read_text().splitlines()
    i = next(k for k, ln in enumerate(L) if ln.strip() == "$atoms")
    n = int(L[i + 1])
    rows = [L[i + 2 + k].split() for k in range(n)]
    sym = [r[0][0].upper() + r[0][1:].lower() for r in rows]
    return Geometry(sym, np.array([[float(v) for v in r[2:5]] for r in rows]) * 0.529177210903)


def mirror_distance(g: Geometry, a: dict | None = None) -> float:
    """Smallest all-atom RMSD of the mirror image laid onto the structure (atoms and linear molecules: 0)."""
    a = a or analyse(g)
    if not a["chiral"]:
        return float(a["improper_best_rmsd_A"])
    return float(min(a["improper_best_rmsd_A"], mirror_rmsd(g, starts=100)))


def scan(rx_root: Path) -> list[dict]:
    """Every ORCA output with a thermochemistry block in the reaction folder (attempt folders left out), plus
    single-atom species (no frequency job; G from the standard formulas, no rotation)."""
    import json
    import re
    rx_root = Path(rx_root)
    out = []
    for o in sorted(rx_root.rglob("*.out")):
        rel = o.relative_to(rx_root).as_posix()
        if "/attempts/" in f"/{rel}":
            continue
        m = re.findall(r"Point Group:\s*(\S+),\s*Symmetry Number:\s*(\d+)", o.read_text(errors="replace"))
        if not m:
            continue
        g = hess_geometry(o.with_suffix(".hess"))
        a = analyse(g)
        d = mirror_distance(g, a)
        e = {"out": rel, "orca_point_group": m[-1][0], "orca_sigma": int(m[-1][1]), "sigma": int(a["sigma"]),
             "rotations": a["proper"], "improper": a["improper"], "chiral": bool(d > CHIRAL_CUT_A),
             "mirror_distance_A": round(d, 4), "n_atoms": len(g.symbols)}
        if (rx_root.name, rel) in NOTES:
            e["note"] = NOTES[(rx_root.name, rel)]
        ov = OVERRIDES.get((rx_root.name, rel))
        if ov:                                      # his decision replaces the geometric verdict; analysis kept
            e["analysis_sigma"], e["analysis_chiral"] = e["sigma"], e["chiral"]
            e.update(ov)
        out.append(e)
    atoms = []                                           # single atoms: thermo.atom, no frequency job
    fj = rx_root / "01_ts/fragments.json"
    if fj.exists():
        atoms += [f"01_ts/fragments/{n}/{v['job']}.out" for n, v in json.loads(fj.read_text(encoding="utf-8")).items()
                  if v.get("G_source")]
    gj = rx_root / "03_solvation/gas.json"              # SN2 solvation check, gas phase
    if gj.exists():
        atoms += [f"{v['job']}.out" for v in json.loads(gj.read_text(encoding="utf-8"))["species"].values()
                  if v.get("G_source", "").startswith("standard formulas")]
    for rel in atoms:
        out.append({"out": rel, "orca_point_group": "atom", "orca_sigma": 1, "sigma": 1, "rotations": [],
                    "improper": [], "chiral": False, "mirror_distance_A": 0.0, "n_atoms": 1,
                    "note": "single atom, no frequency job: G from the standard formulas (pipeline/thermo.atom), "
                            "no rotation"})
    return out


def _toml_value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, list):
        return "[" + ", ".join(_toml_value(x) for x in v) + "]"
    return '"' + str(v).replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_settings(rx_root: Path) -> Path:
    rx_root = Path(rx_root)
    L = ["# Rotational symmetry numbers and mirror images (J. Picione, 2026-12-01). Written by",
         "# `python -m pipeline.symmetry write <reaction folder>` from the frequency geometries (.hess files).",
         "# Every free energy that enters a reported value is ORCA's plus the correction of its entry:",
         "#   G = G(ORCA) + RT ln(sigma / orca_sigma) - RT ln 2 if chiral",
         f"# Convention: {REFERENCE}.",
         "# sigma: proper rotations (identity included) that map the structure onto itself within 0.01 A (all-atom RMSD).",
         "# chiral: the mirror image cannot be laid onto the structure within 0.1 A (mirror_distance_A). Below 0.1 A the",
         "# two mirror images are closer than the thermal motion of the soft modes, so they are one well, not two.",
         "# orca_point_group / orca_sigma: what ORCA printed and used, kept for the record.",
         "# correction_298K_kJ: the correction at 298.15 K (information; the code uses RT at the temperature of each use).",
         "",
         "[convention]",
         f"reference = {_toml_value(REFERENCE)}",
         'rule = "G = G(ORCA) + RT ln(sigma / orca_sigma) - RT ln 2 if chiral"',
         f"rotation_tolerance_A = {TOL_A}",
         f"chiral_cut_A = {CHIRAL_CUT_A}", ""]
    for e in scan(rx_root):
        L.append("[[species]]")
        for k in ("out", "orca_point_group", "orca_sigma", "sigma", "rotations", "improper", "chiral",
                  "mirror_distance_A", "n_atoms", "analysis_sigma", "analysis_chiral", "note"):
            if k in e:
                L.append(f"{k} = {_toml_value(e[k])}")
        L.append(f"correction_298K_kJ = {round(float(correction_from(e, 298.15)), 3)}")
        L.append("")
    p = rx_root / SETTINGS
    p.write_text("\n".join(L), encoding="utf-8")
    return p


_CACHE: dict = {}


def settings(rx_root: Path) -> dict:
    import tomllib
    p = Path(rx_root) / SETTINGS
    key = (str(p.resolve()), p.stat().st_mtime_ns)
    if key not in _CACHE:
        d = tomllib.loads(p.read_text(encoding="utf-8"))
        _CACHE[key] = {"convention": d["convention"], "species": {e["out"]: e for e in d["species"]}}
    return _CACHE[key]


def correction_from(e: dict, T: float = 298.15) -> float:
    """G correction (kJ/mol) of one settings entry at temperature T."""
    return RT_LN(T) * (np.log(e["sigma"] / e["orca_sigma"]) - (np.log(2.0) if e["chiral"] else 0.0))


def entry(rx_root: Path, out) -> dict:
    rx_root = Path(rx_root)
    rel = Path(out)
    rel = (rel.resolve().relative_to(rx_root.resolve()) if rel.is_absolute() else rel).as_posix()
    sp = settings(rx_root)["species"]
    if rel not in sp:
        raise KeyError(f"{rel}: not in {rx_root.name}/{SETTINGS}; run `python -m pipeline.symmetry write`")
    return sp[rel]


def correction_kj(rx_root: Path, out, T: float = 298.15) -> float:
    """G correction (kJ/mol) of the species whose ORCA output is `out` (absolute, or relative to the reaction
    folder): RT ln(σ/σ_ORCA) − RT ln 2 if chiral."""
    return float(correction_from(entry(rx_root, out), T))


def check(rx_root: Path) -> list[str]:
    """Differences between the settings file and a fresh analysis (empty: they agree)."""
    old = settings(rx_root)["species"]
    new = {e["out"]: e for e in scan(rx_root)}
    bad = ([f"{k}: missing in the settings" for k in new if k not in old]
           + [f"{k}: in the settings, no longer on disk" for k in old if k not in new])
    for k in sorted(set(old) & set(new)):
        for f in ("orca_sigma", "sigma", "chiral"):
            if old[k][f] != new[k][f]:
                bad.append(f"{k}: {f} {old[k][f]} in the settings, {new[k][f]} now")
    return bad


if __name__ == "__main__":
    import sys
    cmd, folders = sys.argv[1], sys.argv[2:]
    for f in folders:
        if cmd == "write":
            print("written", write_settings(Path(f)))
        elif cmd == "check":
            b = check(Path(f))
            print(Path(f).name, "agrees with a fresh analysis" if not b else "\n".join(b))
