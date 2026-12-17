#!/usr/bin/env python3
"""Route B18 bounded GAP orders for W3 and centralizer of X."""
from __future__ import annotations
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def main():
    D = 3
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)

    def gl(p):
        return "PermList([" + ",".join(str(x + 1) for x in p) + "])"

    script = "\n".join([
        "SizeScreen([10000,24]);;",
        "x:=" + gl(gx) + ";;",
        "y:=" + gl(gy) + ";;",
        "G:=Group(x,y);;",
        'Print("GORDER3=",Size(G),"\\n");',
        'Print("CORDER3=",Size(Centralizer(G,x)),"\\n");',
        "QUIT;",
    ])
    proc = subprocess.run(["gap", "-q"], input=script, text=True,
                          capture_output=True, timeout=30)
    parsed = {}
    for line in proc.stdout.splitlines():
        if line.startswith("GORDER3="):
            parsed["GORDER3"] = int(line.split("=", 1)[1].strip())
        if line.startswith("CORDER3="):
            parsed["CORDER3"] = int(line.split("=", 1)[1].strip())
    g3 = parsed.get("GORDER3")
    c3 = parsed.get("CORDER3")
    g2 = 362797056000000
    c2 = 3499200
    out = dict(
        source="routeB18_gap_W3",
        gap_returncode=proc.returncode,
        GORDER3=g3,
        CORDER3=c3,
        digits_G3=len(str(g3)) if g3 else None,
        digits_C3=len(str(c3)) if c3 else None,
        log_G3=math.log(g3) if g3 else None,
        log_C3=math.log(c3) if c3 else None,
        log_index3=(math.log(g3) - math.log(c3)) if (g3 and c3) else None,
        W2_log_G=math.log(g2),
        W2_log_C=math.log(c2),
        W2_log_index=math.log(g2) - math.log(c2),
    )
    p = ROOT / "output/routeB18_gap_W3.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
