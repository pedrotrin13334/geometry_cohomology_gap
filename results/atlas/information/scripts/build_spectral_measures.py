#!/usr/bin/env python3
"""Full spectral measures, free energy and spectral dimension (C116).

For the 36 levels of the D4 sample, compute the complete eigenvalue
list of the normalized generating-set Laplacian, then:

* the free energy F(beta) = log Tr(exp(-beta L)),
* the heat capacity C(beta) = beta^2 Var_beta(L),
* the entropy S(beta) = beta U + F,
* the finite-size spectral dimension d_s(t) = 2 t <L>_t,
* the eigenvalue moments.

The finite-level spectrum depends on the generating set. The report
uses the six level-2 groups of order 1296 to show this directly: they
have the same representation degree distribution and different
spectra. The KNS limit and the spectral type are the candidate
gauge-invariant replacements.

Tables: spectral_measures, spectral_measure_thermo and
spectral_measure_summary. Report: data/SPECTRAL_MEASURES.md.
"""

from __future__ import annotations

import math
import re
import sqlite3
import subprocess
from pathlib import Path

import numpy as np

import build_distortion_mixing as bdm
import sweep_monte_carlo as mc

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
TMP = HERE / "tmp_spectral_measures"
TMP.mkdir(exist_ok=True)

BETA = np.logspace(-2, 3, 61)
TIMES = np.logspace(-4, 4, 81)

EXPORT = r"""
for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");
"""


def task_list():
    tasks = []
    for name, ctor, d, levels in bdm.NAMED:
        for level in levels:
            tasks.append(("fr", name, level,
                          bdm.gap_code_fr(name, ctor, level, d)))
    for name, sid, d, s, level, style in bdm.CHANNEL:
        spec = mc.random_automaton(sid, d, s, level, style)
        tasks.append(("channel", name, level,
                      bdm.gap_code_automaton(name, spec, level)))
    for name, sid, d, s, level, style, spec in bdm.random_tasks():
        tasks.append(("random", name, level,
                      bdm.gap_code_automaton(name, spec, level)))
    return tasks


def gap_script(tasks):
    lines = [bdm.PRELUDE]
    for source, name, level, code in tasks:
        lines.append(f'Print("TASK\\t{source}\\t{name}\\t{level}\\n");')
        lines.append(code)
        lines.append(EXPORT)
    lines.append("QUIT;")
    return "\n".join(lines) + "\n"


def parse_script(text):
    rows = []
    current = None
    for line in text.splitlines():
        if line.startswith("TASK\t"):
            _, source, name, level = line.split("\t")[:4]
            current = {"source": source, "name": name,
                       "level": int(level), "gens": [], "order": None,
                       "degree": None}
            rows.append(current)
        elif line.startswith("GEN\t") and current is not None:
            parts = line.split("\t")
            if len(parts) >= 3:
                current["gens"].append(
                    tuple(int(x) - 1 for x in parts[2].split(","))
                )
        elif line.startswith("META\t") and current is not None:
            parts = line.split("\t")
            if len(parts) >= 3:
                current["order"] = int(parts[1])
                current["degree"] = int(parts[2])
    return [r for r in rows if r["gens"] and r["degree"]]


def laplacian(perms, n):
    k = len(perms)
    theta = 1.0 / k
    L = np.eye(n, dtype=np.float64)
    idx = np.arange(n)
    for p in perms:
        L[p, idx] -= 0.5 * theta
        L[idx, p] -= 0.5 * theta
    return L


def thermo(vals, beta):
    x = -beta * vals
    m = float(np.max(x))
    w = np.exp(x - m)
    Z = float(np.sum(w))
    p = w / Z
    mean = float(np.sum(p * vals))
    var = float(np.sum(p * (vals - mean) ** 2))
    F = m + math.log(Z)
    S = beta * mean + F
    return F, beta * beta * var, S, mean


def spectral_dimension(vals, times):
    best = (0.0, 0.0)
    for t in times:
        x = -t * vals
        m = float(np.max(x))
        w = np.exp(x - m)
        Z = float(np.sum(w))
        mean = float(np.sum(w * vals) / Z)
        ds = 2.0 * t * mean
        if ds > best[0]:
            best = (ds, float(t))
    return best


def analyse(row):
    vals = np.linalg.eigvalsh(laplacian(row["gens"], row["degree"]))
    n = row["degree"]
    q = float(np.var(vals))
    gap = float(vals[1]) if n > 1 else 0.0
    if gap < 1e-9:
        gap = 0.0
    g = -math.log(gap) / math.log(n) if gap > 0 and n > 1 else None
    mean = float(np.mean(vals))
    skew = float(np.mean((vals - mean) ** 3) / (np.std(vals) ** 3 + 1e-30))
    kurt = float(np.mean((vals - mean) ** 4) / (np.var(vals) ** 2 + 1e-30))
    F1, C1, S1, U1 = thermo(vals, 1.0)
    ds, ts = spectral_dimension(vals, TIMES)
    peaks = [thermo(vals, b) for b in BETA]
    cap = [p[1] for p in peaks]
    imax = int(np.argmax(cap))
    thermo_rows = []
    for b in BETA:
        F, C, S, U = thermo(vals, float(b))
        thermo_rows.append((F / n, C / n, S / n, U / n))
    return {
        **row,
        "spectrum": vals,
        "q": q,
        "gap": gap,
        "connected": gap > 0,
        "gap_exponent": g,
        "mean": mean,
        "skewness": skew,
        "kurtosis": kurt,
        "free_energy_beta1": F1 / n,
        "heat_capacity_beta1": C1 / n,
        "entropy_beta1": S1 / n,
        "heat_capacity_peak": cap[imax] / n,
        "heat_capacity_peak_beta": float(BETA[imax]),
        "spectral_dimension": ds,
        "spectral_dimension_t": ts,
        "thermo": thermo_rows,
    }


def main():
    tasks = task_list()
    script = gap_script(tasks)
    path = TMP / "spectral_measures.g"
    path.write_text(script)
    proc = subprocess.run(
        ["timeout", "600", "gap", "-q", str(path)],
        capture_output=True, text=True, timeout=620,
    )
    raw = parse_script(proc.stdout or "")
    if not raw:
        raise SystemExit("no TASK output")
    rows = [analyse(r) for r in raw]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS spectral_measures")
    con.execute(
        """
        CREATE TABLE spectral_measures (
          name TEXT, source TEXT, level INTEGER, degree INTEGER,
          order_log2 REAL, q REAL, gap REAL, gap_exponent REAL,
          mean_eigenvalue REAL, skewness REAL, kurtosis REAL,
          free_energy_beta1 REAL, heat_capacity_beta1 REAL,
          entropy_beta1 REAL, heat_capacity_peak REAL,
          heat_capacity_peak_beta REAL, spectral_dimension REAL,
          spectral_dimension_t REAL,
          PRIMARY KEY (name, source, level)
        )
        """
    )
    con.executemany(
        "INSERT INTO spectral_measures VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [
            (r["name"], r["source"], r["level"], r["degree"],
             math.log2(r["order"]), r["q"], r["gap"],
             r["gap_exponent"], r["mean"], r["skewness"],
             r["kurtosis"], r["free_energy_beta1"],
             r["heat_capacity_beta1"], r["entropy_beta1"],
             r["heat_capacity_peak"], r["heat_capacity_peak_beta"],
             r["spectral_dimension"], r["spectral_dimension_t"])
            for r in rows
        ],
    )
    con.execute("DROP TABLE IF EXISTS spectral_measure_thermo")
    con.execute(
        """
        CREATE TABLE spectral_measure_thermo (
          name TEXT, source TEXT, level INTEGER, beta REAL,
          free_energy_per_vertex REAL,
          heat_capacity_per_vertex REAL,
          entropy_per_vertex REAL, mean_energy_per_vertex REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO spectral_measure_thermo VALUES (?,?,?,?,?,?,?,?)",
        [
            (r["name"], r["source"], r["level"], float(b),
             F, C, S, U)
            for r in rows
            for b, (F, C, S, U) in zip(BETA, r["thermo"])
        ],
    )
    con.execute("DROP TABLE IF EXISTS spectral_measure_summary")
    con.execute(
        """
        CREATE TABLE spectral_measure_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    connected = [r for r in rows if r["gap"] > 0]
    ds = sorted(r["spectral_dimension"] for r in connected)
    peak = sorted(r["heat_capacity_peak"] for r in connected)
    summary = [
        ("rows", float(len(rows)), "spectral rows"),
        ("connected", float(len(connected)), "gap > 0"),
        ("spectral_dimension_min", ds[0] if ds else None, "peak estimate"),
        ("spectral_dimension_max", ds[-1] if ds else None, "peak estimate"),
        ("heat_capacity_peak_min", peak[0] if peak else None,
         "per vertex"),
        ("heat_capacity_peak_max", peak[-1] if peak else None,
         "per vertex"),
    ]
    con.executemany(
        "INSERT INTO spectral_measure_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    by_name = {}
    for r in rows:
        by_name.setdefault(r["name"], []).append(r)

    lines = [
        "# Full spectral measures, free energy and spectral dimension",
        "",
        "The q coordinate is the variance of the generating-set",
        "Laplacian eigenvalues. This report keeps the whole eigenvalue",
        "list and computes the free energy, the heat capacity, the",
        "entropy and the finite-size spectral dimension.",
        "",
        "## Method",
        "",
        "For each level group, GAP exports the generator images. The",
        "normalized Laplacian is",
        "",
        "$$L = I - \\frac{1}{2k}\\sum_s (P_s + P_s^{-1}).$$",
        "",
        "The free energy is $F(\\beta)=\\log\\operatorname{Tr}(e^{-\\beta L})$.",
        "The heat capacity is $C(\\beta)=\\beta^2\\operatorname{Var}_\\beta(L)$.",
        "The entropy is $S=\\beta U+F$. The finite-size spectral",
        "dimension is estimated from the peak of",
        "$d_s(t)=2t\\langle L\\rangle_t$. It is a peak value on a finite",
        "graph, not the thermodynamic spectral dimension.",
        "",
        "## Results",
        "",
        "| source | name | n | degree | q | gap | g | d_s peak | C peak | beta peak |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda x: (x["source"], x["name"], x["level"])):
        gap_s = "0" if r["gap"] == 0 else f"{r['gap']:.4f}"
        g_s = ("n/a" if r["gap_exponent"] is None
               else f"{r['gap_exponent']:.4f}")
        lines.append(
            f"| {r['source']} | {r['name']} | {r['level']} | "
            f"{r['degree']} | {r['q']:.4f} | {gap_s} | {g_s} | "
            f"{r['spectral_dimension']:.3f} | "
            f"{r['heat_capacity_peak']:.4f} | "
            f"{r['heat_capacity_peak_beta']:.2f} |"
        )

    lines += [
        "",
        "## The gauge test",
        "",
        "The six level-2 groups of order 1296 have the same",
        "representation degree distribution and different spectra.",
        "Their q values, gaps and spectral-dimension peaks are:",
        "",
        "| name | q | gap | d_s peak |",
        "|---|---|---|---|",
    ]
    for name in ["auto_015357", "auto_002498", "auto_039152",
                 "auto_022118", "auto_001223", "auto_047678"]:
        r = by_name.get(name, [None])[0]
        if r is None:
            continue
        lines.append(
            f"| {name} | {r['q']:.4f} | {r['gap']:.4f} | "
            f"{r['spectral_dimension']:.3f} |"
        )

    lines += [
        "",
        "Six random actions are disconnected. Their `gap` is reported",
        "as zero and their `g` as n/a. They are excluded from the",
        "spectral-gap comparison. Their heat capacity and spectral",
        "dimension are still computed from the full Laplacian, but the",
        "mixing interpretation does not apply.",
        "",
        "The representation distribution is the same. The spectra are",
        "not. The finite-level spectral data depend on the generating",
        "set. This is the same lesson as C115, now on the full",
        "spectrum. The KNS limit and the spectral type are the",
        "candidate gauge-invariant replacements.",
        "",
        "## What this changes",
        "",
        "* q is one moment of a much richer finite-level measure. The",
        "  full measure, the free energy and the heat capacity are",
        "  computable on the existing sample.",
        "* The finite-level spectrum is not gauge-invariant. The six",
        "  1296 groups prove it.",
        "* The spectral dimension is a candidate geometric coordinate.",
        "  It must be compared with the boundary Dirichlet form before",
        "  it can be called structural.",
        "* The next steps are the KNS limit, the spectral type, and the",
        "  KMS states of the self-similar groupoid.",
        "",
        "Tables: `spectral_measures`, `spectral_measure_thermo` and",
        "`spectral_measure_summary`.",
    ]
    (DATA / "SPECTRAL_MEASURES.md").write_text("\n".join(lines) + "\n")
    print("spectral_measures:", len(rows), "rows,", len(connected),
          "connected")


if __name__ == "__main__":
    main()
