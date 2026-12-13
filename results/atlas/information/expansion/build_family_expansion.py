#!/usr/bin/env python3
"""Build and insert the 2026-12-12 family expansion.

Families:
  - V_d(G) fixed towers for G = A_d, S_d (d=4..10) and the regular
    groups D8, Q8, S3, V4, C4.  Level 2 has class, extension and Gibbs
    data.  Level 3 has class and extension data.
  - Generating-set realizations at level 2: minimal (top generators plus
    one base block) against all-blocks.
  - The growing alternating tower A_6 wr A_5 at level 2.
  - The 648 sibling, levels 1 to 6.
  - The standard GS(3) recursion b=(a,1,b), levels 1 to 6.

Tables touched: tree_axis, campaign_bits, campaign_family,
fixed_alternating_bounds, and the new fixed_tower_limits.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
OUT = DATA / "family_expansion.json"

REG = {
    "D8reg": ("V8_D8_min", "D8 regular"),
    "Q8reg": ("V8_Q8_min", "Q8 regular"),
    "S3reg": ("V6_S3_min", "S3 regular"),
    "V4reg": ("V4_V4_min", "V4 regular"),
    "C4reg": ("V4_C4_min", "C4 regular"),
}
ALL = {
    "V4_A_all": "A4",
    "V5_A_all": "A5",
    "V10_A_all": "A10",
    "V4_S_all": "S4",
    "V10_S_all": "S10",
}


def log2(x: float) -> float:
    return math.log(x) / math.log(2.0)


def load_classes():
    rows = {}
    for line in (HERE / "wreath_classes.tsv").read_text().splitlines():
        p = line.split("\t")
        if len(p) < 11:
            continue
        rows[p[0]] = {
            "name": p[0],
            "d": int(p[1]),
            "G": int(p[2]),
            "k1": int(p[3]),
            "k2": int(p[4]),
            "k3": int(p[5]),
            "a2": float(p[6]),
            "a3": float(p[7]),
            "ainf": float(p[8]),
        }
    return rows


def load_gibbs():
    out = {}
    lines = (HERE / "family_gibbs.tsv").read_text().splitlines()
    header = lines[0].split("\t")
    idx = {h: i for i, h in enumerate(header)}
    for line in lines[1:]:
        p = line.split("\t")
        if len(p) < len(header):
            continue
        key = (p[idx["name"]], int(p[idx["n"]]))
        rec = out.setdefault(key, {})
        w = p[idx["weight"]]
        if w == "uniform":
            rec["q"] = float(p[idx["heat_capacity"]]) if p[idx["heat_capacity"]] else None
            rec["m2"] = float(p[idx["m2"]]) if p[idx["m2"]] else None
        elif w == "skew":
            rec["H"] = float(p[idx["entropy_bits"]]) if p[idx["entropy_bits"]] else None
        elif w == "kubo_mori":
            rec["kubo"] = float(p[idx["kubo_mori_bits"]]) if p[idx["kubo_mori_bits"]] else None
    return out


def record(name, tier, label, n, family, alpha, iota, q, H, order_log2,
           m2=None, kubo=None, classes=None, extension_bits=None):
    ci = alpha * order_log2 if alpha is not None and order_log2 else None
    ext = extension_bits
    idx = None
    if alpha is not None and iota is not None and q is not None:
        idx = math.sqrt(alpha * alpha + iota * iota + q * q)
    complete = alpha is not None and iota is not None and q is not None
    return {
        "name": name,
        "tier": tier,
        "tier_label": label,
        "n": n,
        "family": family,
        "order_log2": order_log2,
        "classes": classes,
        "alpha": alpha,
        "iota": iota,
        "q": q,
        "H": H,
        "m2": m2,
        "kubo": kubo,
        "extension_bits": ext,
        "class_information": ci,
        "index": idx,
        "status": "complete" if complete else "partial",
        "source": "family_expansion_20261212",
    }


def make_records():
    cls = load_classes()
    gib = load_gibbs()
    recs = []
    limits = []

    for key, c in sorted(cls.items()):
        d, G = c["d"], c["G"]
        if key in REG:
            act, flab = REG[key]
        else:
            act = f"V{d}_{key[0]}_min"
            flab = f"{key[0]}_{d}"
        g2 = gib.get((act, 2), {})
        order2 = (d + 1) * log2(G)
        ext2 = log2(G)
        iota2 = ext2 / order2
        recs.append(record(act, 8, "V_d(G) towers", 2, flab, c["a2"], iota2,
                           g2.get("q"), g2.get("H"), order2,
                           m2=g2.get("m2"), kubo=g2.get("kubo"),
                           classes=c["k2"], extension_bits=ext2))
        order3 = (1 + d + d * d) * log2(G)
        ext3 = (d + 1) * log2(G)
        iota3 = ext3 / order3
        recs.append(record(act, 8, "V_d(G) towers", 3, flab, c["a3"], iota3,
                           None, None, order3,
                           classes=c["k3"], extension_bits=ext3))
        if key[0] in ("A", "S") and key[1:].isdigit():
            limits.append({
                "d": d, "local": key[0], "group": key,
                "order2_log2": order2, "k2": str(c["k2"]),
                "alpha2": c["a2"], "k3": str(c["k3"]), "alpha3": c["a3"],
                "alpha_limit": c["ainf"],
                "upper_alpha": math.log(c["k1"]) / math.log(G),
                "lower_bound_old": None,
            })

    for all_name, base in sorted(ALL.items()):
        c = cls[base]
        d, G = c["d"], c["G"]
        g2 = gib.get((all_name, 2), {})
        order2 = (d + 1) * log2(G)
        ext2 = log2(G)
        iota2 = ext2 / order2
        recs.append(record(all_name, 8, "V_d(G) realizations", 2,
                           f"{base} all-blocks", c["a2"], iota2,
                           g2.get("q"), g2.get("H"), order2,
                           m2=g2.get("m2"), kubo=g2.get("kubo"),
                           classes=c["k2"], extension_bits=ext2))

    g2 = gib.get(("growing_alt_A6_A5", 2), {})
    order = 360 ** 5 * 60
    k = 1036
    alpha = math.log(k) / math.log(order)
    order_log2 = log2(order)
    ext = log2(60)
    recs.append(record("growing_alt_A6_A5", 3, "alternating wreath towers", 2,
                       "A_6 wr A_5", alpha, ext / order_log2, g2.get("q"),
                       g2.get("H"), order_log2, m2=g2.get("m2"),
                       kubo=g2.get("kubo"), classes=k, extension_bits=ext))

    orders = [6, 648, 816293376]
    classes = [3, 17, 702]
    iotas = {1: 0.0, 2: 0.27676702515809}
    exts = {1: 0.0, 2: 2.584962500721156}
    for n in range(1, 7):
        g = gib.get(("sibling648", n), {})
        alpha = (math.log(classes[n - 1]) / math.log(orders[n - 1])
                 if n <= 3 else None)
        olog = log2(orders[n - 1]) if n <= 3 else None
        recs.append(record("sibling648", 9, "sibling 648", n, "648 sibling",
                           alpha, iotas.get(n), g.get("q"), g.get("H"), olog,
                           m2=g.get("m2"), kubo=g.get("kubo"),
                           classes=(classes[n - 1] if n <= 3 else None),
                           extension_bits=exts.get(n)))

    gs_orders = {1: 3, 2: 81}
    gs_classes = {1: 3, 2: 17}
    for n in range(1, 7):
        g = gib.get(("gs3_std", n), {})
        if n in gs_orders:
            alpha = math.log(gs_classes[n]) / math.log(gs_orders[n])
            olog = log2(gs_orders[n])
            iota = 0.0 if n == 1 else None
            ext = 0.0 if n == 1 else None
        else:
            alpha, olog, iota, ext = None, None, None, None
        recs.append(record("gs3_std", 9, "Gupta-Sidki standard", n,
                           "GS(3) b=(a,1,b)", alpha, iota, g.get("q"),
                           g.get("H"), olog, m2=g.get("m2"),
                           kubo=g.get("kubo"),
                           classes=(gs_classes.get(n)), extension_bits=ext))
    return recs, limits


def main():
    recs, limits = make_records()
    OUT.write_text(json.dumps({"records": recs, "limits": limits}, indent=1,
                              default=str) + "\n")
    con = sqlite3.connect(DB)
    cur = con.cursor()
    names = sorted({r["name"] for r in recs})
    marks = ",".join("?" * len(names))
    for table in ("tree_axis", "campaign_bits", "campaign_family"):
        cur.execute(f"DELETE FROM {table} WHERE name IN ({marks})", names)

    cur.execute("""CREATE TABLE IF NOT EXISTS fixed_tower_limits(
        d INTEGER, local TEXT, group_name TEXT, order2_log2 REAL,
        k2 TEXT, alpha2 REAL, k3 TEXT, alpha3 REAL, alpha_limit REAL,
        upper_alpha REAL, lower_bound_old REAL, source TEXT,
        PRIMARY KEY(d, local))""")
    cur.execute("DELETE FROM fixed_tower_limits WHERE source=?",
                ("family_expansion_20261212",))

    import collections
    by_name = collections.defaultdict(list)
    for r in recs:
        by_name[r["name"]].append(r)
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

    for lim in limits:
        if lim["local"] == "A":
            row = cur.execute(
                "SELECT lower_alpha FROM fixed_alternating_bounds WHERE d=?",
                (lim["d"],)).fetchone()
            lim["lower_bound_old"] = row[0] if row else None
        cur.execute("""INSERT OR REPLACE INTO fixed_tower_limits(
            d,local,group_name,order2_log2,k2,alpha2,k3,alpha3,alpha_limit,
            upper_alpha,lower_bound_old,source) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (lim["d"], lim["local"], lim["group"], lim["order2_log2"],
             lim["k2"], lim["alpha2"], lim["k3"], lim["alpha3"],
             lim["alpha_limit"], lim["upper_alpha"], lim["lower_bound_old"],
             "family_expansion_20261212"))
        if lim["local"] == "A":
            cur.execute("""UPDATE fixed_alternating_bounds
                SET level2_classes=?, level2_alpha=?, lower_alpha=? WHERE d=?""",
                (int(lim["k2"]), lim["alpha2"], lim["alpha_limit"], lim["d"]))
    con.commit()

    print(f"records {len(recs)} families {len(by_name)} limits {len(limits)}")
    print("q>alpha among complete records:")
    for r in recs:
        if None not in (r["alpha"], r["q"]) and r["q"] > r["alpha"]:
            print(f"  {r['name']} n={r['n']} q={r['q']:.6f} alpha={r['alpha']:.6f}")
    print("realization q min/all:")
    for all_name, base in sorted(ALL.items()):
        a = next(x for x in recs if x["name"] == all_name)
        m = next(x for x in recs if x["name"] == f"V{cls_d(base)}_{base[0]}_min")
        print(f"  {base}: min {m['q']:.6f} all {a['q']:.6f}")
    print("fixed limits:")
    for lim in limits:
        print(f"  {lim['group']}: alpha2={lim['alpha2']:.6f} "
              f"alpha3={lim['alpha3']:.6f} limit={lim['alpha_limit']:.6f} "
              f"upper={lim['upper_alpha']:.6f} old_lower={lim['lower_bound_old']}")

def cls_d(base):
    return int(base[1:])


if __name__ == "__main__":
    main()
