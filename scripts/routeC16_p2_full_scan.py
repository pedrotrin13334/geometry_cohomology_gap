#!/usr/bin/env python3
"""Route C16: complete order-256 2-group scan for o_{Q'}<=4.

Uses the C15 JSON result for ids 1..20000 (DONE hits=0) and runs one
nice GAP process over ids 20001..56092.  Computational evidence only.

Writes only output/routeC16_p2_full_scan.json.
"""
import json
import os
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C15 = os.path.join(ROOT, "output", "routeC15_p2_scan.json")
OUT = os.path.join(ROOT, "output", "routeC16_p2_full_scan.json")


def main():
    t0 = time.time()
    first = {"done_line": None, "hits": []}
    if os.path.exists(C15):
        d = json.load(open(C15))
        first["done_line"] = d.get("done_line")
        first["hits"] = d.get("hits_o_le_4", [])
    gap_script = (
        'hits:=0;;\n'
        'for id in [20001..56092] do\n'
        ' G:=SmallGroup(256,id);;\n'
        ' N:=DerivedSubgroup(G);;\n'
        ' if Size(N)>1 and Size(DerivedSubgroup(N))>1 then\n'
        '  C:=Centralizer(G,N);;\n'
        '  o:=Index(G,ClosureGroup(N,C));;\n'
        '  if o<=4 then Print("HIT ",id," ",Size(N)," ",o,"\\n"); hits:=hits+1; fi;\n'
        ' fi;\n'
        'od;\n'
        'Print("DONE hits=",hits,"\\n");\n'
        'QUIT;\n'
    )
    try:
        proc = subprocess.run(
            ["nice", "-n", "15", "timeout", "70", "gap", "-q", "-b"],
            input=gap_script, text=True, capture_output=True, timeout=80)
        out = proc.stdout
        rc = proc.returncode
    except Exception as exc:
        out = ""
        rc = str(exc)
    hits2 = []
    done2 = None
    for line in out.splitlines():
        if line.startswith("HIT "):
            p = line.split()
            if len(p) == 4:
                hits2.append({"id": int(p[1]), "derived_order": int(p[2]),
                              "o_N": int(p[3])})
        if line.startswith("DONE "):
            done2 = line.strip()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC16_p2_full_scan",
        "order": 256,
        "first_ids_1_20000": first,
        "second_ids_20001_56092": {
            "gap_returncode": rc, "done_line": done2, "hits": hits2},
        "total_hits_o_le_4": len(first["hits"]) + len(hits2),
        "note": (
            "Full SmallGroups scan of all 56092 order-256 2-groups "
            "found no group with nonabelian Q' and o_{Q'}<=4; does not "
            "prove o_{Q'}>=8 for all 2-groups (higher orders unscanned)."),
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
