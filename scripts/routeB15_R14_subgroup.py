#!/usr/bin/env python3
"""Route B15 GAP membership/growth test of R14 commuters over R13 subgroup."""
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
    r13 = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())[
        "commuters_outside_XWVZ"]
    r14 = json.loads((ROOT / "output/routeB15_search_R14.json").read_text())[
        "commuter_words"]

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

    base_words = [W, V, Z] + r13
    base_perms = [ev(w) for w in base_words]
    r14_perms = [ev(w) for w in r14]

    lines = ["x:=" + gl(gx) + ";;", "y:=" + gl(gy) + ";;"]
    for i, p in enumerate(base_perms):
        lines.append(f"p{i}:={gl(p)};;")
    for i, p in enumerate(r14_perms):
        lines.append(f"r{i}:={gl(p)};;")
    base_names = ",".join(["x"] + [f"p{i}" for i in range(len(base_perms))])
    lines.append("G:=Group(" + base_names + ");;")
    lines.append('Print("START=",Size(G),"\\n");')
    lines.append("rlist:=[" + ",".join(f"r{i}" for i in range(len(r14_perms))) + "];;")
    lines.append("for i in [1..Length(rlist)] do")
    lines.append("  H:=Group(Concatenation(GeneratorsOfGroup(G),[rlist[i]]));")
    lines.append("  if Size(H)>Size(G) then")
    lines.append('    Print("FILL=",i," SIZE=",Size(H),"\\n");')
    lines.append("    G:=H;")
    lines.append("  fi;")
    lines.append("od;")
    lines.append('Print("FINAL=",Size(G),"\\n");')
    lines.append("QUIT;")
    proc = subprocess.run(["gap", "-q"], input="\n".join(lines), text=True,
                          capture_output=True, timeout=60)
    parsed = {}
    fills = []
    for line in proc.stdout.splitlines():
        if line.startswith("START="):
            parsed["start"] = int(line.split("=")[1])
        elif line.startswith("FINAL="):
            parsed["final"] = int(line.split("=")[1])
        elif line.startswith("FILL="):
            parts = line.split()
            idx = int(parts[0].split("=")[1])
            size = int(parts[1].split("=")[1])
            fills.append((idx, size))
    out = dict(
        source="routeB15_R14_subgroup",
        gap_returncode=proc.returncode,
        base_subgroup_size=parsed.get("start"),
        final_subgroup_size=parsed.get("final"),
        fills=[dict(r14_index=i - 1, word=r14[i - 1], new_size=sz)
               for i, sz in fills],
        full_centralizer_order=3499200,
        r14_perm_count=len(r14_perms),
    )
    p = ROOT / "output/routeB15_R14_subgroup.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
