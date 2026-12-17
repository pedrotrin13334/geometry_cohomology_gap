#!/usr/bin/env python3
"""Route B16 light length-15 probe from R14 commuters + GAP fill test."""
from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens

INV = (2, 3, 0, 1)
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
    X = gens[0]

    def ev(w):
        p = ident.copy()
        for li in w:
            p = p[gens[li]]
        return p

    def gl(p):
        return "PermList([" + ",".join(str(int(x) + 1) for x in p) + "])"

    found = {}
    for w in r14:
        for li in range(4):
            if li != INV[w[-1]]:
                ww = list(w) + [li]
                p = ev(ww)
                if np.array_equal(p[X], X[p]):
                    found.setdefault(p.tobytes(), ww)
            if li != INV[w[0]]:
                ww = [li] + list(w)
                p = ev(ww)
                if np.array_equal(p[X], X[p]):
                    found.setdefault(p.tobytes(), ww)

    new_words = list(found.values())
    new_perms = [np.frombuffer(k, dtype=np.uint16) for k in found]

    base_words = [W, V, Z] + r13
    base_perms = [ev(w) for w in base_words]
    lines = ["x:=" + gl(gx) + ";;", "y:=" + gl(gy) + ";;"]
    for i, p in enumerate(base_perms):
        lines.append(f"p{i}:={gl(p)};;")
    for i, p in enumerate(new_perms):
        lines.append(f"r{i}:={gl(p)};;")
    base_names = ",".join(["x"] + [f"p{i}" for i in range(len(base_perms))])
    lines.append("G:=Group(" + base_names + ");;")
    lines.append('Print("BASE=",Size(G),"\\n");')
    if new_perms:
        rlist = "[" + ",".join(f"r{i}" for i in range(len(new_perms))) + "]"
        lines.append(f"rlist:={rlist};;")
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
                          capture_output=True, timeout=40)
    parsed = {}
    fills = []
    for line in proc.stdout.splitlines():
        if line.startswith("BASE="):
            parsed["base"] = int(line.split("=")[1])
        elif line.startswith("FINAL="):
            parsed["final"] = int(line.split("=")[1])
        elif line.startswith("FILL="):
            a, b = line.split()
            fills.append((int(a.split("=")[1]), int(b.split("=")[1])))

    out = dict(
        source="routeB16_R15_probe",
        r14_extensions_tested=len(r14),
        commuter_words_found=len(new_words),
        unique_new_commuter_perms=len(new_perms),
        base_subgroup_size=parsed.get("base"),
        fills=[dict(probe_index=i - 1, word=new_words[i - 1], new_size=sz)
               for i, sz in fills],
        final_subgroup_size=parsed.get("final"),
        full_centralizer_order=3499200,
        note=("Probe only: one-letter left/right extensions of the 119 R14 "
              "commuters; not an exhaustive R15 search."),
    )
    p = ROOT / "output/routeB16_R15_probe.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
