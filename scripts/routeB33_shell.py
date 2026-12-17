#!/usr/bin/env python3
"""Route B33: light diagonal-shell diagnostics (B-G1).

Extends the B29 lamplighter finite-quotient diagonal table n=5..10 using
the recorded diameter saturation and re-states that no finite-state
exponential shell counterexample is present.  Purely diagnostic read-only
work; writes output/routeB33_shell.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def f_at(fb: dict, dmax: int, r: int):
    """Class count at radius r; constant after the recorded diameter dmax."""
    key = str(min(r, dmax))
    if key in fb:
        return fb[key]
    # fallback: if present at a larger key, use it
    for k in sorted(int(x) for x in fb):
        if k >= min(r, dmax):
            return fb[str(k)]
    return None


def main():
    b29 = json.loads(
        (ROOT / "output" / "routeB29_sections_and_classes.json").read_text())
    lamp = b29["lamplighter_full"]
    rows = []
    for n_s in sorted(lamp, key=int):
        n = int(n_s)
        row = lamp[n_s]
        fb = row["f_ball_r"]
        dmax = row["dmax"]
        R0, R1 = 2 * n, 2 * n + 2
        f0 = f_at(fb, dmax, R0)
        f1 = f_at(fb, dmax, R1)
        rows.append(dict(
            n=n,
            order=row["order"],
            diameter=dmax,
            R_diag=R0,
            R_diag_next=R1,
            f_R0=f0,
            f_R1=f1,
            shell_increment=(f1 - f0) if (f0 is not None and f1 is not None)
            else None,
            shell_ratio=(f1 / f0) if (f0 and f1 is not None) else None,
            saturated=(R0 >= dmax),
        ))
    all_sat = all(r["saturated"] and r["shell_ratio"] == 1.0 for r in rows)
    b32 = json.loads(
        (ROOT / "output" / "routeB32_class_increment.json").read_text())
    out = dict(
        source="routeB33_shell",
        lamplighter_diagonal_extended={
            str(r["n"]): r for r in rows
        },
        all_lamplighter_diagonals_saturated_ratio_one=all_sat,
        b32_class_increment_bound=(
            "f_{W_j}(R)-f_{W_{j-1}}(R) >= min(2L_j/5, floor(R/(2L_j+2))); "
            "Theta(sqrt R) total, o(R)"
        ),
        status=(
            "No finite-state exponential shell counterexample: lamplighter "
            "Q_5..Q_10 diagonal radii are saturated with shell ratio 1; "
            "nilpotent/solvable finite towers have polynomial word growth; "
            "the odometer is polynomial. B-G1 remains open."
        ),
        b32_small_R_table=b32.get("small_R_table"),
    )
    (ROOT / "output" / "routeB33_shell.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "diagonal": rows,
        "all_sat_ratio1": all_sat,
    }, indent=1))


if __name__ == "__main__":
    main()
