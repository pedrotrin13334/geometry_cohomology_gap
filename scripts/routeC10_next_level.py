#!/usr/bin/env python3
"""Route C10: next-level Basilica second-derived growth and a2t status.

Runs one light single-process GAP computation (nice -n 15, timeout 60s)
for Basilica level quotients 4 and 5 to obtain |G|, |G'|, |G''|, and reads
the existing atlas rows for a2t_e18bc378b8.  No auxiliary files are
written (GAP script is passed on stdin).

Writes only output/routeC10_next_level.json.
"""
import json
import math
import os
import sqlite3
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC10_next_level.json")


def gap_basilica():
    script = (
        'LoadPackage("fr");;\n'
        'LoadPackage("geometry_cohomology_gap");;\n'
        'G := BasilicaGroup;;\n'
        'for n in [4,5] do\n'
        '  P := SelfSimilarLevelQuotient(G,n);;\n'
        '  D1 := DerivedSubgroup(P);;\n'
        '  D2 := DerivedSubgroup(D1);;\n'
        '  Print("ROW ", n, " ", Size(P), " ", Size(D1), " ", Size(D2), "\\n");\n'
        'od;\n'
        'QUIT;\n'
    )
    try:
        proc = subprocess.run(
            ["nice", "-n", "15", "timeout", "60", "gap", "-q", "-b"],
            input=script, text=True, capture_output=True, timeout=75)
        out = proc.stdout + "\n" + proc.stderr
    except Exception as exc:
        return {"error": str(exc), "rows": []}
    rows = []
    for line in out.splitlines():
        if line.startswith("ROW "):
            parts = line.split()
            if len(parts) == 5:
                n, o, d1, d2 = map(int, parts[1:])
                rows.append({
                    "n": n, "order": o, "derived1": d1, "derived2": d2,
                    "log2_order": math.log2(o),
                    "log2_derived1": math.log2(d1),
                    "log2_derived2": math.log2(d2),
                    "log2_derived2_over_2_pow_n": math.log2(d2) / (2 ** n),
                    "log2_index_order_over_derived2":
                        math.log2(o) - math.log2(d2),
                })
    return {"returncode": proc.returncode, "rows": rows,
            "raw_tail": out.strip().splitlines()[-8:]}


def atlas_a2t():
    con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    cur = con.cursor()
    row = cur.execute(
        "select id,degree from presentation where name='a2t_e18bc378b8'"
    ).fetchone()
    if not row:
        return {"levels": []}
    pid, deg = row
    out = []
    for n, ot, ob, d2, st in cur.execute(
            "select n,order_text,order_bits,derived2,status from level "
            "where presentation_id=? order by n", (pid,)):
        rec = {"n": n, "order_text": ot, "order_bits": ob,
               "derived2": d2, "status": st, "degree": deg}
        try:
            order = int(ot)
            rec["log2_order"] = math.log2(order)
            rec["log2_order_over_3_pow_n"] = math.log2(order) / (3 ** n)
            if d2 not in (None, "", "-"):
                d2i = int(d2)
                rec["log2_derived2"] = math.log2(d2i)
                rec["log2_derived2_over_3_pow_n"] = (
                    math.log2(d2i) / (3 ** n))
                rec["log2_index_order_over_derived2"] = (
                    math.log2(order) - math.log2(d2i))
        except Exception:
            pass
        out.append(rec)
    return {"levels": out}


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC10_next_level",
    }
    result["basilica_level4_5_gap"] = gap_basilica()
    result["a2t_e18bc378b8_atlas"] = atlas_a2t()
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
