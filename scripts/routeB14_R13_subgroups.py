#!/usr/bin/env python3
"""Route B14 bounded GAP subgroup-size queries with R13 commuters."""
from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

W = [3, 3, 0, 1, 0, 3, 0, 1, 0, 1]
V = [1, 1, 0, 3, 3, 2, 3, 3, 2, 1, 1]
Z = [1, 1, 0, 0, 3, 3, 2, 3, 3, 0, 1, 1]


def main():
    search = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())
    r13 = search["commuters_outside_XWVZ"]
    D = 2
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    gens = [np.array(gx, dtype=np.uint16), np.array(gy, dtype=np.uint16)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)

    def ev(w):
        p = ident.copy()
        for li in w:
            p = p[gens[li]]
        return p

    def gl(p):
        return "PermList([" + ",".join(str(int(x) + 1) for x in p) + "])"

    perms = [ev(W), ev(V), ev(Z)] + [ev(w) for w in r13]
    lines = [
        "x:=" + gl(gx) + ";;",
        "y:=" + gl(gy) + ";;",
    ]
    for i, p in enumerate(perms):
        lines.append(f"p{i}:={gl(p)};;")
    lines += [
        'Print("BASE=",Size(Group(x,p0,p1,p2)),"\\n");',
        'Print("PLUS0=",Size(Group(x,p0,p1,p2,p3)),"\\n");',
        'Print("PLUSALL=",Size(Group(x,p0,p1,p2,p3,p4,p5,p6)),"\\n");',
        "QUIT;",
    ]
    proc = subprocess.run(["gap", "-q"], input="\n".join(lines), text=True,
                          capture_output=True, timeout=40)
    parsed = {}
    for line in proc.stdout.splitlines():
        for key in ("BASE", "PLUS0", "PLUSALL"):
            if line.startswith(key + "="):
                parsed[key] = int(line.split("=", 1)[1].strip())
    full = 3499200
    out = dict(
        source="routeB14_R13_subgroups",
        gap_returncode=proc.returncode,
        subgroup_sizes=parsed,
        full_centralizer_order=full,
        indices=dict(
            base=(full // parsed["BASE"] if "BASE" in parsed else None),
            plus0=(full // parsed["PLUS0"] if "PLUS0" in parsed else None),
            plusall=(full // parsed["PLUSALL"] if "PLUSALL" in parsed else None),
        ),
    )
    p = ROOT / "output/routeB14_R13_subgroups.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
