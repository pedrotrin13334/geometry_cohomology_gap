#!/usr/bin/env python3
"""Route A audit data:
- exact finite bounds M_S(T), E_S(T) in Lemma RA7/RA8;
- atlas named-family level summaries (primes/alphabet, order bits,
  derived2 values, growth labels) read-only from atlas.sqlite.
"""
import json, math, os, sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def smooth_numbers(primes, Tmax):
    vals = {1}
    for p in primes:
        new = set()
        for v in vals:
            x = v
            while x <= 10**30:
                new.add(x)
                x *= p
                if x == v: break
        vals |= new
    # clean duplicates and sort
    vals = sorted(vals)
    return vals

def M_E(primes, Tmax):
    vals = smooth_numbers(primes, Tmax)
    out = []
    lcm_so_far = 1
    # lcm of all smooth numbers <= M_S(T) computed incrementally
    idx = 0
    for T in range(1, Tmax+1):
        M = vals[T-1]
        while idx < len(vals) and vals[idx] <= M:
            lcm_so_far = lcm_so_far * vals[idx] // math.gcd(lcm_so_far, vals[idx])
            idx += 1
        out.append({"T": T, "M_S(T)": M, "E_S(T)": lcm_so_far})
    return out

def main():
    res = {"lemma_RA7_tables": {
        "S={2}": M_E([2], 8),
        "S={2,3}": M_E([2,3], 8),
        "S={2,3,5}": M_E([2,3,5], 8),
    }}
    db = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
    con = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    cur = con.cursor()
    names = ["grig012", "basilica", "hanoi3", "gs3", "fg"]
    atlas = {}
    for name in names:
        row = cur.execute("select id,name,family,params,degree from presentation where name=?", (name,)).fetchone()
        if not row: continue
        pid, nm, fam, params, deg = row
        levels = cur.execute(
            "select n,order_bits,classes,prime,exponent,derived2,center,status "
            "from level where presentation_id=? order by n", (pid,)).fetchall()
        growth = cur.execute(
            "select finite,metabelian,heuristic_label,excluded_reason,alpha,class_rate "
            "from growth where presentation_id=?", (pid,)).fetchone()
        atlas[name] = {
            "id": pid, "family": fam, "params": params, "degree": deg,
            "levels": [
                {"n": r[0], "order_bits": r[1], "classes": r[2],
                 "prime": r[3], "exponent": r[4], "derived2": r[5],
                 "center": r[6], "status": r[7]}
                for r in levels
            ],
            "growth": None if growth is None else {
                "finite": growth[0], "metabelian": growth[1],
                "heuristic_label": growth[2], "excluded_reason": growth[3],
                "alpha": growth[4], "class_rate": growth[5],
            },
        }
    res["atlas_named_families"] = atlas
    # global growth label and family counts
    res["atlas_family_counts"] = dict(cur.execute(
        "select family,count(*) from presentation group by family").fetchall())
    res["atlas_growth_labels"] = dict(cur.execute(
        "select heuristic_label,count(*) from growth group by heuristic_label").fetchall())
    outpath = os.path.join(ROOT, "output", "routeA_type_derived_audit.json")
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res["lemma_RA7_tables"], indent=1))
    print("atlas names:", list(atlas))
    print("wrote", outpath)

if __name__ == "__main__":
    main()
