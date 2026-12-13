#!/usr/bin/env python3
"""Audit the finite-group axis census and, when complete, insert it."""
import glob, json, math, sqlite3
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"
rows = {}
for f in glob.glob(str(HERE / "census_*.tsv")):
    for line in Path(f).read_text().splitlines():
        p = line.split("\t")
        if len(p) < 9 or p[0] != "CENSUS":
            continue
        try:
            q = float(Fraction(p[6])) if "/" in p[6] else float(p[6])
            rows[(int(p[1]), int(p[2]))] = {
                "order": int(p[1]), "id": int(p[2]), "size": int(p[3]),
                "classes": int(p[4]), "alpha": float(p[5]), "q": q,
                "derived": int(p[7]), "iota": float(p[8]),
            }
        except Exception:
            pass
rows = list(rows.values())
print("groups", len(rows), "orders", len({r['order'] for r in rows}))
if not rows:
    raise SystemExit
alphas = [r["alpha"] for r in rows]
qs = [r["q"] for r in rows]
iotas = [r["iota"] for r in rows]
print("alpha range", min(alphas), max(alphas))
print("q range", min(qs), max(qs))
print("iota range", min(iotas), max(iotas))
viol = [r for r in rows if r["q"] > r["alpha"]]
print("q>alpha", len(viol), "of", len(rows))
for r in sorted(viol, key=lambda x: x["q"] - x["alpha"], reverse=True)[:12]:
    print(f"  order {r['order']} id {r['id']} alpha={r['alpha']:.4f} q={r['q']:.4f}")
print("known checks:")
for r in rows:
    if r["order"] in (2, 3, 6, 8):
        print(f"  order {r['order']} id {r['id']} k={r['classes']} alpha={r['alpha']:.4f} q={r['q']:.4f} der={r['derived']} iota={r['iota']:.4f}")
# correlations
if len(rows) > 2:
    xs, ys = [r["alpha"] for r in rows], [r["q"] for r in rows]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    cov = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    sx = math.sqrt(sum((x-mx)**2 for x in xs)); sy = math.sqrt(sum((y-my)**2 for y in ys))
    if sx*sy > 0:
        print("alpha-q correlation", cov/(sx*sy))
    else:
        print("alpha-q correlation undefined (constant column)")
Path(HERE / "finite_axis_census.json").write_text(json.dumps(rows, indent=1))
# insert only when the census looks complete or on demand
if len(rows) > 6000:
    con = sqlite3.connect(DB); cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS finite_axis_census(
        ord INTEGER, gid INTEGER, size INTEGER, classes INTEGER,
        alpha REAL, q REAL, derived_order INTEGER, iota REAL, source TEXT,
        PRIMARY KEY(ord,gid,source))""")
    for r in rows:
        cur.execute("INSERT OR REPLACE INTO finite_axis_census VALUES (?,?,?,?,?,?,?,?,?)",
                    (r["order"], r["id"], r["size"], r["classes"], r["alpha"],
                     r["q"], r["derived"], r["iota"], "smallgroups_2_255"))
    con.commit()
    print("inserted", len(rows), "rows into finite_axis_census")
else:
    print("not inserted: census incomplete")
