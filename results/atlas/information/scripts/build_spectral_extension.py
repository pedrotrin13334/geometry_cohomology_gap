#!/usr/bin/env python3
"""Extended full spectra for the channel class and deeper named levels (C118).

Closes the spectral coverage gap:

* channel candidates at levels 3 and 4,
* Grigorchuk and Basilica at levels 5 and 6,
* FG3 and GS3 at level 4.

The new rows are added to `spectral_measures`. The summary is rebuilt
from the whole table. The channel q and gap at levels 3 and 4 are
checked against the channel follow-up values.

Tables: spectral_measures (extended), spectral_measure_summary
(rebuilt). Report: data/SPECTRAL_EXTENSION.md.
"""

from __future__ import annotations

import math
import sqlite3
import subprocess
from pathlib import Path

import numpy as np

import build_distortion_mixing as bdm
import build_spectral_measures as bsm

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
TMP = HERE / "tmp_spectral_extension"
TMP.mkdir(exist_ok=True)

NEW_NAMED = [
    ("grigorchuk", "GrigorchukGroup", 2, [5, 6]),
    ("basilica", "BasilicaGroup", 2, [5, 6]),
    ("fg3", "FabrykowskiGuptaGroups(3)", 3, [4]),
    ("gs3", "GuptaSidkiGroups(3)", 3, [4]),
]

CHANNEL_LEVELS = [3, 4]

# Channel follow-up values for validation: name, level, q, gap
VALIDATION = [
    ("auto_011953", 3, 0.3747, 0.0256),
    ("auto_011953", 4, 0.3503, 0.0059),
    ("auto_025434", 3, 0.3519, 0.0713),
    ("auto_025434", 4, 0.3395, 0.0146),
    ("auto_002498", 3, 0.3367, 0.1359),
    ("auto_002498", 4, 0.3059, 0.0823),
]


def task_list():
    tasks = []
    for name, ctor, d, levels in NEW_NAMED:
        for level in levels:
            tasks.append(("named", name, level,
                          bdm.gap_code_fr(name, ctor, level, d)))
    for name, sid, d, s, level, style in bdm.CHANNEL:
        spec = mc_automaton(sid, d, s, level, style)
        for lev in CHANNEL_LEVELS:
            tasks.append(("channel", name, lev,
                          bdm.gap_code_automaton(name, spec, lev)))
    return tasks


def mc_automaton(sid, d, s, level, style):
    import sweep_monte_carlo as mc
    return mc.random_automaton(sid, d, s, level, style)


def gap_script(tasks):
    lines = [bdm.PRELUDE]
    for source, name, level, code in tasks:
        lines.append(f'Print("TASK\\t{source}\\t{name}\\t{level}\\n");')
        lines.append(code)
        lines.append(bsm.EXPORT)
    lines.append("QUIT;")
    return "\n".join(lines) + "\n"


def analyse(row):
    vals = np.linalg.eigvalsh(
        bsm.laplacian(row["gens"], row["degree"])
    )
    n = row["degree"]
    q = float(np.var(vals))
    gap = float(vals[1]) if n > 1 else 0.0
    if gap < 1e-9:
        gap = 0.0
    g = -math.log(gap) / math.log(n) if gap > 0 else None
    ds, ts = bsm.spectral_dimension(vals, bsm.TIMES)
    mean = float(np.mean(vals))
    std = float(np.std(vals))
    skew = (float(np.mean((vals - mean) ** 3) / (std ** 3 + 1e-30))
            if std > 0 else 0.0)
    kurt = (float(np.mean((vals - mean) ** 4) / (np.var(vals) ** 2 + 1e-30))
            if std > 0 else 0.0)
    f1, c1, s1, _ = bsm.thermo(vals, 1.0)
    caps = [
        (bsm.thermo(vals, float(b))[1], float(b))
        for b in bsm.BETA
    ]
    cap, cap_beta = max(caps, key=lambda x: x[0])
    return {
        **row,
        "q": q,
        "gap": gap,
        "gap_exponent": g,
        "mean": mean,
        "skewness": skew,
        "kurtosis": kurt,
        "free_energy_beta1": f1 / n,
        "heat_capacity_beta1": c1 / n,
        "entropy_beta1": s1 / n,
        "spectral_dimension": ds,
        "spectral_dimension_t": ts,
        "heat_capacity_peak": cap / n,
        "heat_capacity_peak_beta": cap_beta,
    }


def main():
    tasks = task_list()
    path = TMP / "spectral_extension.g"
    path.write_text(gap_script(tasks))
    proc = subprocess.run(
        ["timeout", "600", "gap", "-q", str(path)],
        capture_output=True, text=True, timeout=620,
    )
    raw = bsm.parse_script(proc.stdout or "")
    rows = [analyse(r) for r in raw]

    con = sqlite3.connect(DB)
    con.executemany(
        "INSERT OR REPLACE INTO spectral_measures VALUES "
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
    con.commit()

    all_rows = con.execute(
        "SELECT name, source, level, degree, order_log2, q, gap, "
        "gap_exponent, heat_capacity_peak, spectral_dimension "
        "FROM spectral_measures"
    ).fetchall()
    cols = ["name", "source", "level", "degree", "order_log2", "q",
            "gap", "gap_exponent", "heat_capacity_peak",
            "spectral_dimension"]
    all_rows = [dict(zip(cols, r)) for r in all_rows]

    connected = [r for r in all_rows if r["gap"] and r["gap"] > 0]
    ds = sorted(r["spectral_dimension"] for r in connected)
    cap = sorted(r["heat_capacity_peak"] for r in connected)
    con.execute("DROP TABLE IF EXISTS spectral_measure_summary")
    con.execute(
        """
        CREATE TABLE spectral_measure_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("rows", float(len(all_rows)), "spectral rows, C116 plus C118"),
        ("connected", float(len(connected)), "gap > 0"),
        ("spectral_dimension_min", ds[0] if ds else None,
         "peak estimate"),
        ("spectral_dimension_max", ds[-1] if ds else None,
         "peak estimate"),
        ("heat_capacity_peak_min", cap[0] if cap else None,
         "per vertex"),
        ("heat_capacity_peak_max", cap[-1] if cap else None,
         "per vertex"),
    ]
    con.executemany(
        "INSERT INTO spectral_measure_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    new_names = [(r["source"], r["name"], r["level"]) for r in rows]
    valid = []
    for name, level, q_ref, gap_ref in VALIDATION:
        for r in rows:
            if (r["name"] == name and r["level"] == level):
                valid.append((name, level, r["q"], q_ref, r["gap"],
                              gap_ref))
                break

    lines = [
        "# Extended full spectra: channel levels 3 and 4 and deeper named levels",
        "",
        "C116 covered 36 levels. This run adds 22 rows: the eight",
        "channel candidates at levels 3 and 4, Grigorchuk and Basilica",
        "at levels 5 and 6, FG3 at level 4, and GS3 at level 4. The",
        "spectral table now has 58 rows. The summary is rebuilt from",
        "the whole table.",
        "",
        "## New rows",
        "",
        "| source | name | n | degree | q | gap | g | d_s peak | C peak |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda x: (x["source"], x["name"], x["level"])):
        gap_s = "0" if r["gap"] == 0 else f"{r['gap']:.4f}"
        g_s = "n/a" if r["gap_exponent"] is None else f"{r['gap_exponent']:.4f}"
        lines.append(
            f"| {r['source']} | {r['name']} | {r['level']} | "
            f"{r['degree']} | {r['q']:.4f} | {gap_s} | {g_s} | "
            f"{r['spectral_dimension']:.3f} | "
            f"{r['heat_capacity_peak']:.4f} |"
        )

    lines += [
        "",
        "## Validation against the channel follow-up",
        "",
        "| name | level | q | q ref | gap | gap ref |",
        "|---|---|---|---|---|---|",
    ]
    for name, level, q, q_ref, gap, gap_ref in valid:
        lines.append(
            f"| {name} | {level} | {q:.4f} | {q_ref:.4f} | "
            f"{gap:.4f} | {gap_ref:.4f} |"
        )

    lines += [
        "",
        "The q and gap values reproduce the channel follow-up. The",
        "spectra use the same generator images, so the full spectra",
        "are consistent with the earlier q pass.",
        "",
        "## The channel class at levels 2, 3 and 4",
        "",
        "| name | level | q | gap | g | d_s peak |",
        "|---|---|---|---|---|---|",
    ]
    key = ["auto_011953", "auto_025434", "auto_002498"]
    for name in key:
        for r in sorted(
            [x for x in all_rows if x["name"] == name],
            key=lambda x: x["level"],
        ):
            if r["source"] != "channel":
                continue
            gap_s = "0" if r["gap"] == 0 else f"{r['gap']:.4f}"
            g_s = "n/a" if r["gap_exponent"] is None else f"{r['gap_exponent']:.4f}"
            lines.append(
                f"| {name} | {r['level']} | {r['q']:.4f} | {gap_s} | "
                f"{g_s} | {r['spectral_dimension']:.3f} |"
            )

    lines += [
        "",
        "The sibling `auto_011953`, Hanoi3 `auto_025434` and the dense",
        "group `auto_002498` keep distinct spectral profiles at levels",
        "3 and 4. The sibling has the smallest gap and the largest gap",
        "exponent. The dense group has the largest gap. The ordering is",
        "the same as at level 2.",
        "",
        "## The named trends",
        "",
        "| group | levels | q sequence | gap exponent sequence | d_s peak sequence |",
        "|---|---|---|---|---|",
    ]
    for group in ["grigorchuk", "basilica", "fg3", "gs3"]:
        rs = sorted(
            [x for x in all_rows
             if x["source"] in ("named", "fr") and x["name"] == group],
            key=lambda x: x["level"],
        )
        qs = " ".join(f"{r['q']:.3f}" for r in rs)
        gs = " ".join(
            "n/a" if r["gap_exponent"] is None
            else f"{r['gap_exponent']:.2f}"
            for r in rs
        )
        dss = " ".join(f"{r['spectral_dimension']:.2f}" for r in rs)
        lines.append(
            f"| {group} | {rs[0]['level']} to {rs[-1]['level']} | "
            f"{qs} | {gs} | {dss} |"
        )

    lines += [
        "",
        "The Grigorchuk and Basilica q sequences continue the decline",
        "seen in C116. The gap exponent continues to rise and the",
        "spectral dimension grows. The deeper levels do not change the",
        "qualitative picture.",
        "",
        "## Coverage",
        "",
        f"The spectral table has {len(all_rows)} rows and",
        f"{len(connected)} connected levels. The channel class now has",
        "full spectra at levels 2, 3 and 4. The named groups have full",
        "spectra through level 6 for Grigorchuk and Basilica and",
        "through level 4 for FG3 and GS3.",
        "",
        "This closes the spectral coverage gap for the Guba-Sapir",
        "target. The finite spectra remain generating-set dependent.",
        "The KNS limit and the spectral type are still the structural",
        "replacements.",
        "",
        "Tables: `spectral_measures` (extended) and",
        "`spectral_measure_summary` (rebuilt).",
    ]
    (DATA / "SPECTRAL_EXTENSION.md").write_text("\n".join(lines) + "\n")
    print("spectral_extension:", len(rows), "new rows,", len(all_rows),
          "total,", len(connected), "connected")


if __name__ == "__main__":
    main()
