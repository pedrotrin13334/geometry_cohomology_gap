#!/usr/bin/env python3
"""Route B27 cycle-length spectra of X_D through D=6."""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def cycles(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            c = []
            j = i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = p[j]
            out.append(c)
    return out


def main():
    rows = []
    for D in range(1, 7):
        ms = {d: d + 4 for d in range(1, D + 1)}
        gx, _ = build_gens(D, ms)
        cs = cycles(gx)
        hist = Counter(len(c) for c in cs)
        maxlen = max(hist)
        zero_in_max = any(0 in c and len(c) == maxlen for c in cs)
        rows.append(dict(
            D=D, degree=len(gx), max_cycle_length=maxlen,
            expected_3_pow_D=3 ** D,
            unique_max=(hist[maxlen] == 1),
            zero_in_max=zero_in_max,
            second_max=(max([l for l in hist if l < maxlen], default=None)),
            cycle_hist={str(k): v for k, v in sorted(hist.items())},
        ))
    out = dict(
        source="routeB27_cycle_spectrum",
        rows=rows,
        all_unique_max_and_zero=all(
            r["max_cycle_length"] == r["expected_3_pow_D"]
            and r["unique_max"] and r["zero_in_max"] for r in rows),
    )
    p = ROOT / "output/routeB27_cycle_spectrum.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
