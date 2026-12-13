#!/usr/bin/env python3
"""Build and insert the V_d(H) census and the growing-rank variants.

V_d(H): every transitive group H of degree d=2..9, level 2 complete
(alpha, iota=1/(d+1), heat capacity) and level 3 with alpha and iota.
Growing rank: H wr S_n and H wr A_n for H=A5,S5,A6,S6, n=2..12,
with the three axes at each n.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
OUT = DATA / "vH_grank_expansion.json"


def log2(x):
    return math.log(x) / math.log(2.0)


def load_gibbs(path):
    out = {}
    p = Path(path)
    if not p.exists():
        return out
    lines = p.read_text().splitlines()
    header = lines[0].split("\t")
    idx = {h: i for i, h in enumerate(header)}
    for line in lines[1:]:
        f = line.split("\t")
        if len(f) < len(header):
            continue
        key = (f[idx["name"]], int(f[idx["n"]]))
        rec = out.setdefault(key, {})
        w = f[idx["weight"]]
        if w == "uniform":
            rec["q"] = float(f[idx["heat_capacity"]]) if f[idx["heat_capacity"]] else None
            rec["m2"] = float(f[idx["m2"]]) if f[idx["m2"]] else None
        elif w == "skew":
            rec["H"] = float(f[idx["entropy_bits"]]) if f[idx["entropy_bits"]] else None
        elif w == "kubo_mori":
            rec["kubo"] = float(f[idx["kubo_mori_bits"]]) if f[idx["kubo_mori_bits"]] else None
    return out


def record(name, tier, label, n, alpha, iota, q, H, order_log2,
           classes=None, extension_bits=None, m2=None, kubo=None):
    ci = alpha * order_log2 if alpha is not None and order_log2 else None
    idx = None
    if alpha is not None and iota is not None and q is not None:
        idx = math.sqrt(alpha * alpha + iota * iota + q * q)
    complete = alpha is not None and iota is not None and q is not None
    return {
        "name": name, "tier": tier, "tier_label": label, "n": n,
        "alpha": alpha, "iota": iota, "q": q, "H": H,
        "order_log2": order_log2, "classes": classes,
        "extension_bits": extension_bits, "class_information": ci,
        "m2": m2, "kubo": kubo, "index": idx,
        "status": "complete" if complete else "partial",
        "source": "vH_grank_20261212",
    }


def main():
    gib_vh = load_gibbs(HERE / "vH_gibbs.tsv")
    gib_gr = load_gibbs(HERE / "grank_gibbs.tsv")
    recs = []

    for path in sorted(HERE.glob("vH_census_*.out")):
        for line in path.read_text().splitlines():
            if not line.startswith("CLASS\t"):
                continue
            p = line.split("\t")
            name, d, size = p[1], int(p[2]), int(p[4])
            k2, k3 = int(p[6]), int(p[7])
            a2, a3 = float(p[8]), float(p[9])
            g = gib_vh.get((name, 2), {})
            o2 = (d + 1) * log2(size)
            e2 = log2(size)
            recs.append(record(name, 10, "V_d(H) census", 2, a2, e2 / o2,
                               g.get("q"), g.get("H"), o2, classes=k2,
                               extension_bits=e2, m2=g.get("m2"),
                               kubo=g.get("kubo")))
            o3 = (1 + d + d * d) * log2(size)
            e3 = (d + 1) * log2(size)
            recs.append(record(name, 10, "V_d(H) census", 3, a3, e3 / o3,
                               None, None, o3, classes=k3,
                               extension_bits=e3))

    for tag in ("A5S", "S5S", "A5A", "A6S", "S6S", "A6A"):
        path = HERE / f"grank_{tag}.out"
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if not line.startswith("CLASS\t"):
                continue
            p = line.split("\t")
            name, n = p[1], int(p[2])
            k = int(p[5])
            alpha, iota, olog = float(p[6]), float(p[7]), float(p[8])
            g = gib_gr.get((name, 1), {})
            recs.append(record(name, 4, "growing rank", n, alpha, iota,
                               g.get("q"), g.get("H"), olog, classes=k,
                               extension_bits=iota * olog, m2=g.get("m2"),
                               kubo=g.get("kubo")))

    OUT.write_text(json.dumps({"records": recs}, indent=1, default=str) + "\n")

    con = sqlite3.connect(DB)
    cur = con.cursor()
    names = sorted({r["name"] for r in recs})
    marks = ",".join("?" * len(names))
    for table in ("tree_axis", "campaign_bits", "campaign_family"):
        cur.execute(f"DELETE FROM {table} WHERE name IN ({marks})", names)
    by_name = {}
    for r in recs:
        by_name.setdefault(r["name"], []).append(r)
        cur.execute("""INSERT INTO tree_axis(
            name,n,cloud_alpha,class_information,class_entropy,log2_order,
            extension_Ialpha,extension_Ialpha_full,iota,extension_Ialpha_out,
            extension_kernel,gibbs_skew_entropy,gibbs_m2,heat_capacity,
            kubo_mori_bits) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (r["name"], r["n"], r["alpha"], r["class_information"], None,
             r["order_log2"], r["extension_bits"], None, r["iota"],
             r["extension_bits"], None, r["H"], r["m2"], r["q"], r["kubo"]))
        cur.execute("""INSERT INTO campaign_bits(
            name,tier,tier_label,n,class_information,class_negentropy,
            extension_information,gibbs_information,total_bits,alpha,iota,
            heat_capacity,information_index,status)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (r["name"], r["tier"], r["tier_label"], r["n"],
             r["class_information"], None, r["extension_bits"], r["H"],
             None, r["alpha"], r["iota"], r["q"], r["index"], r["status"]))
    for name, rs in by_name.items():
        rs = sorted(rs, key=lambda x: x["n"])
        alphas = [r["alpha"] for r in rs if r["alpha"] is not None]
        iotas = [r["iota"] for r in rs if r["iota"] is not None]
        qs = [r["q"] for r in rs if r["q"] is not None]
        inds = [r["index"] for r in rs if r["index"] is not None]
        cur.execute("""INSERT INTO campaign_family(
            name,tier,tier_label,levels,first_n,last_n,max_alpha,max_iota,
            max_q,max_index) VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (name, rs[0]["tier"], rs[0]["tier_label"], len(rs),
             rs[0]["n"], rs[-1]["n"],
             max(alphas) if alphas else None,
             max(iotas) if iotas else None,
             max(qs) if qs else None,
             max(inds) if inds else None))
    con.commit()

    print(f"records {len(recs)} families {len(by_name)}")
    vh = [r for r in recs if r["tier_label"] == "V_d(H) census" and r["n"] == 2]
    gr = [r for r in recs if r["tier_label"] == "growing rank"]
    print(f"V(H) level 2 complete {sum(r['status']=='complete' for r in vh)}/{len(vh)}")
    print(f"growing rank complete {sum(r['status']=='complete' for r in gr)}/{len(gr)}")
    print("q>alpha in V(H) level 2:")
    bad = [r for r in vh if r["q"] is not None and r["q"] > r["alpha"]]
    print(f"  {len(bad)} of {len(vh)}")
    for r in sorted(bad, key=lambda x: x["q"] - x["alpha"], reverse=True)[:12]:
        print(f"  {r['name']} alpha={r['alpha']:.4f} q={r['q']:.4f}")
    print("V(H) q range:", min(r["q"] for r in vh if r["q"] is not None),
          max(r["q"] for r in vh if r["q"] is not None))


if __name__ == "__main__":
    main()
