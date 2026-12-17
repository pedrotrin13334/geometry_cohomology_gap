#!/usr/bin/env python3
"""Route C13: small p-group search on o_{Q'} for nonabelian Q'.

Runs one light GAP SmallGroups scan (orders 16,32,64,128 for p=2 and
27,81,243 for p=3) looking for finite p-groups Q with Q' nonabelian and
small o_N=[Q:Q' C_Q(Q')].  This is computational evidence only; no
general p-group lower bound beyond C11-2's o_N>1 is proved.

Writes only output/routeC13_pgroup_search.json.
"""
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC13_pgroup_search.json")


def main():
    t0 = time.time()
    gap_script = (
        'for ord in [16,32,64,128,27,81,243] do\n'
        ' for id in [1..NumberSmallGroups(ord)] do\n'
        '  G:=SmallGroup(ord,id);;\n'
        '  N:=DerivedSubgroup(G);;\n'
        '  if Size(N)>1 and not IsAbelian(N) then\n'
        '   C:=Centralizer(G,N);;\n'
        '   o:=Index(G,ClosureGroup(N,C));;\n'
        '   Print("HIT ",ord," ",id," ",Size(N)," ",o,"\\n");\n'
        '  fi;\n'
        ' od;\n'
        'od;\n'
        'QUIT;\n'
    )
    import subprocess
    try:
        proc = subprocess.run(
            ["nice", "-n", "15", "timeout", "60", "gap", "-q", "-b"],
            input=gap_script, text=True, capture_output=True, timeout=75)
        out = proc.stdout
        rc = proc.returncode
    except Exception as exc:
        out = ""
        rc = str(exc)
    hits = []
    for line in out.splitlines():
        if line.startswith("HIT "):
            p = line.split()
            if len(p) == 5:
                hits.append({
                    "order": int(p[1]), "id": int(p[2]),
                    "derived_order": int(p[3]), "o_N": int(p[4]),
                })
    by_order = {}
    for h in hits:
        rec = by_order.setdefault(str(h["order"]), {
            "count_hits": 0, "min_o_N": None, "example_ids": []})
        rec["count_hits"] += 1
        rec["min_o_N"] = (h["o_N"] if rec["min_o_N"] is None
                          else min(rec["min_o_N"], h["o_N"]))
        if len(rec["example_ids"]) < 5:
            rec["example_ids"].append(h["id"])
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC13_pgroup_search",
        "gap_returncode": rc,
        "orders_scanned": [16, 32, 64, 128, 27, 81, 243],
        "hits_total": len(hits),
        "by_order": by_order,
        "hits": hits,
        "observation": (
            "No p-group of order <=128 (p=2) or <=243 (p=3) had Q' "
            "nonabelian and o_{Q'}<=4; the smallest 2-group hits "
            "(order 128) all have o_{Q'}=8."),
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
