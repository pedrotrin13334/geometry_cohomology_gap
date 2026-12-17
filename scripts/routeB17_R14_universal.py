#!/usr/bin/env python3
"""Route B17: test all 119 R14 W2 commuters for commutation in W3..W6."""
from __future__ import annotations
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def main():
    ws = json.loads((ROOT / "output/routeB15_search_R14.json").read_text())[
        "commuter_words"]
    flags = [True] * len(ws)
    bad_by_D = {}
    for D in range(3, 7):
        ms = {d: d + 4 for d in range(1, D + 1)}
        gx, gy = build_gens(D, ms)
        N = len(gx)
        dt = np.uint16 if N <= 65535 else np.uint32
        gs = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
        for g in list(gs):
            gs.append(np.argsort(g).astype(dt))
        ident = np.arange(N, dtype=dt)
        X = gs[0]
        bad = 0
        for i, w in enumerate(ws):
            p = ident.copy()
            for li in w:
                p = p[gs[li]]
            ok = bool(np.array_equal(p[X], X[p]))
            if not ok:
                bad += 1
                flags[i] = False
        bad_by_D[str(D)] = bad
    universal_indices = [i for i, ok in enumerate(flags) if ok]
    out = dict(
        source="routeB17_R14_universal",
        total_R14_commuters=len(ws),
        bad_by_D=bad_by_D,
        commute_in_W3_and_W6=sum(flags),
        fail_in_some_D=sum(1 for f in flags if not f),
        universal_indices=universal_indices,
    )
    p = ROOT / "output/routeB17_R14_universal.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items()
                      if k != "universal_indices"}, indent=1))


if __name__ == "__main__":
    main()
