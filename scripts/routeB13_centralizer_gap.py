#!/usr/bin/env python3
"""Route B13 bounded GAP queries for exact W2 centralizer structure.

Runs only Size/AbelianInvariants/Exponent/MinimalGeneratingSet queries with
a short timeout; no representative or conjugacy searches.

Writes output/routeB13_centralizer_gap.json.
"""
from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def main():
    D = 2
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)

    def gl(p):
        return "PermList([" + ",".join(str(x + 1) for x in p) + "])"

    gap_script = "\n".join([
        "x:=" + gl(gx) + ";;",
        "y:=" + gl(gy) + ";;",
        "G:=Group(x,y);;",
        'Print("GORDER=",Size(G),"\\n");',
        "C:=Centralizer(G,x);;",
        'Print("CORDER=",Size(C),"\\n");',
        'Print("DERC=",Size(DerivedSubgroup(C)),"\\n");',
        'Print("ABINV=",AbelianInvariants(C),"\\n");',
        'Print("EXPC=",Exponent(C),"\\n");',
        'Print("NILP=",IsNilpotentGroup(C),"\\n");',
        'Print("SOLV=",IsSolvableGroup(C),"\\n");',
        'Print("DGEN=",Length(MinimalGeneratingSet(C)),"\\n");',
        "QUIT;",
    ])
    proc = subprocess.run(["gap", "-q"], input=gap_script, text=True,
                          capture_output=True, timeout=40)
    parsed = {}
    for line in proc.stdout.splitlines():
        for key in ("GORDER", "CORDER", "DERC", "EXPC", "NILP", "SOLV", "DGEN"):
            if line.startswith(key + "="):
                val = line.split("=", 1)[1].strip()
                parsed[key] = val
        if line.startswith("ABINV="):
            parsed["ABINV"] = line.split("=", 1)[1].strip()
    # Normalize booleans/ints.
    for k in ("GORDER", "CORDER", "DERC", "EXPC", "DGEN"):
        if k in parsed:
            parsed[k] = int(parsed[k])
    for k in ("NILP", "SOLV"):
        if k in parsed:
            parsed[k] = (parsed[k] == "true")

    out = dict(
        source="routeB13_centralizer_gap",
        D=2,
        gap_returncode=proc.returncode,
        parsed=parsed,
        subgroup_X_W_V_Z_size=32400,
        index_full_centralizer_over_XWVZ=(
            parsed.get("CORDER", 0) // 32400 if parsed.get("CORDER") else None),
        timeout_seconds=40,
    )
    p = ROOT / "output/routeB13_centralizer_gap.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
