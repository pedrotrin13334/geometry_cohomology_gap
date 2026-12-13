#!/usr/bin/env python3
"""Axis flow along the fixed tower chart V_d(H), d=4..12.

The chart parameter is d. The construction step d -> d+1 adds one
wreath layer, and the axis moves from x(d) to x(d+1). The step vector
is the discrete tangent. The cosine between consecutive steps measures
how stable the flow direction is. The gap alpha2 - alpha_inf measures
how far the finite level is from the chart limit.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"
OUT = HERE / "chart_flow.json"


def load(local):
    con = sqlite3.connect(str(DB))
    rows = []
    for d in range(4, 13):
        name = f"V{d}_{local}_min"
        r = con.execute(
            """
            SELECT alpha, iota, heat_capacity FROM campaign_bits
            WHERE name=? AND n=2
            """,
            (name,),
        ).fetchone()
        lim = con.execute(
            "SELECT alpha_limit FROM fixed_tower_limits WHERE d=? AND local=?",
            (d, local),
        ).fetchone()
        if r and all(v is not None for v in r):
            rows.append(
                {
                    "d": d,
                    "alpha": r[0],
                    "iota": r[1],
                    "q": r[2],
                    "alpha_inf": lim[0] if lim else None,
                }
            )
    con.close()
    return rows


def step(a, b):
    return (b["alpha"] - a["alpha"], b["iota"] - a["iota"], b["q"] - a["q"])


def cosine(u, v):
    nu = math.sqrt(sum(x * x for x in u))
    nv = math.sqrt(sum(x * x for x in v))
    if nu == 0 or nv == 0:
        return None
    return sum(x * y for x, y in zip(u, v)) / (nu * nv)


def main():
    result = {}
    for local in ("A", "S"):
        rows = load(local)
        steps = [step(rows[i], rows[i + 1]) for i in range(len(rows) - 1)]
        cosines = [cosine(steps[i], steps[i + 1]) for i in range(len(steps) - 1)]
        gaps = [
            {
                "d": r["d"],
                "gap": (r["alpha"] - r["alpha_inf"])
                if r["alpha_inf"] is not None
                else None,
            }
            for r in rows
        ]
        result[local] = {
            "rows": rows,
            "steps": [
                {"from": rows[i]["d"], "to": rows[i + 1]["d"], "vector": steps[i]}
                for i in range(len(steps))
            ],
            "step_cosines": cosines,
            "gaps": gaps,
        }
        print(f"=== local {local} ===")
        print(" d   alpha2    iota2     q2        alpha_inf  gap")
        for r in rows:
            gap = (
                r["alpha"] - r["alpha_inf"]
                if r["alpha_inf"] is not None
                else float("nan")
            )
            print(
                f"{r['d']:2d}  {r['alpha']:.6f}  {r['iota']:.6f}  "
                f"{r['q']:.6f}  "
                f"{r['alpha_inf']:.6f}  {gap:.6f}"
                if r["alpha_inf"] is not None
                else f"{r['d']:2d}  {r['alpha']:.6f}  {r['iota']:.6f}  {r['q']:.6f}"
            )
        print("step cosines:", [round(c, 4) if c is not None else None for c in cosines])
    OUT.write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    main()
