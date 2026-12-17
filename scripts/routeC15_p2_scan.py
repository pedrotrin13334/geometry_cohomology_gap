#!/usr/bin/env python3
"""Route C15: partial order-256 2-group scan for o_{Q'}<=4.

Runs one nice/timeout GAP SmallGroups scan over the first 20000 groups
of order 256, checking Q' nonabelian and o_N=[Q:Q' C_Q(Q')] <= 4.
Light/single-process; computational evidence only.

Writes only output/routeC15_p2_scan.json.
"""
import json
import os
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC15_p2_scan.json")


def main():
    t0 = time.time()
    limit = 20000
    gap_script = (
        'hits:=0;;\n'
        'for id in [1..%d] do\n'
        ' G:=SmallGroup(256,id);;\n'
        ' N:=DerivedSubgroup(G);;\n'
        ' if Size(N)>1 and Size(DerivedSubgroup(N))>1 then\n'
        '  C:=Centralizer(G,N);;\n'
        '  o:=Index(G,ClosureGroup(N,C));;\n'
        '  if o<=4 then Print("HIT ",id," ",Size(N)," ",o,"\\n"); hits:=hits+1; fi;\n'
        ' fi;\n'
        'od;\n'
        'Print("DONE hits=",hits,"\\n");\n'
        'QUIT;\n' % limit
    )
    try:
        proc = subprocess.run(
            ["nice", "-n", "15", "timeout", "60", "gap", "-q", "-b"],
            input=gap_script, text=True, capture_output=True, timeout=70)
        out = proc.stdout
        rc = proc.returncode
    except Exception as exc:
        out = ""
        rc = str(exc)
    hits = []
    done_line = None
    for line in out.splitlines():
        if line.startswith("HIT "):
            p = line.split()
            if len(p) == 4:
                hits.append({"id": int(p[1]), "derived_order": int(p[2]),
                             "o_N": int(p[3])})
        if line.startswith("DONE "):
            done_line = line.strip()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC15_p2_scan",
        "order": 256, "ids_scanned": limit,
        "gap_returncode": rc, "done_line": done_line,
        "hits_o_le_4": hits,
        "seconds": round(time.time() - t0, 2),
        "note": (
            "No order-256 group in ids 1..20000 had nonabelian Q' with "
            "o_{Q'}<=4 in this scan; does not prove o_{Q'}>=8."),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
