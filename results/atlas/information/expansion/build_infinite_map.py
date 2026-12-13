#!/usr/bin/env python3
"""Fill the Aleshin axes and assemble the infinite self-similar group map.

The map table records, for each infinite family, the deepest complete
axis vector, the level, the index, the alpha trend, and the property
ledger entries: word growth, conjugacy growth, finite generation and
presentation, branch/just-infinite, torsion, and class-poorness.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DB = ROOT / "data" / "atlas_extended.sqlite"
NOTE = ROOT / "notes" / "INFINITE_GROUP_MAP.md"


def log2(x):
    return math.log(x) / math.log(2.0)


def fill_aleshin(cur):
    orders = {}
    tsv = ROOT.parent / "aleshin" / "aleshin_levels.tsv"
    if tsv.exists():
        for line in tsv.read_text().splitlines()[1:]:
            p = line.split("\t")
            if len(p) >= 2:
                orders[int(p[0])] = int(p[1])
    rows = cur.execute(
        "select n,class_information,extension_information from campaign_bits "
        "where name='aleshin' order by n").fetchall()
    filled = 0
    for n, ci, ei in rows:
        if n not in orders or ci is None or ei is None:
            continue
        lo = log2(orders[n])
        alpha = ci / lo
        iota = ei / lo
        q = cur.execute("select heat_capacity from tree_axis where name='aleshin' and n=?", (n,)).fetchone()
        q = q[0] if q else None
        idx = math.sqrt(alpha * alpha + iota * iota + q * q) if q is not None else None
        cur.execute("update campaign_bits set alpha=?, iota=?, heat_capacity=?, information_index=?, status='complete' where name='aleshin' and n=?", (alpha, iota, q, idx, n))
        cur.execute("update tree_axis set cloud_alpha=?, class_information=?, log2_order=?, extension_Ialpha=?, extension_Ialpha_out=?, iota=? where name='aleshin' and n=?", (alpha, ci, lo, ei, ei, iota, n))
        filled += 1
    if 1 in orders:
        q = cur.execute("select heat_capacity from tree_axis where name='aleshin' and n=1").fetchone()
        q = q[0] if q else None
        lo = log2(orders[1])
        cur.execute("update tree_axis set cloud_alpha=1.0, class_information=?, log2_order=?, extension_Ialpha=0, extension_Ialpha_out=0, iota=0.0 where name='aleshin' and n=1", (1.0, lo))
        if cur.execute("select 1 from campaign_bits where name='aleshin' and n=1").fetchone() is None:
            cur.execute("insert into campaign_bits(name,tier,tier_label,n,class_information,extension_information,gibbs_information,alpha,iota,heat_capacity,information_index,status) values ('aleshin',5,'branch groups',1,1.0,0.0,0.0,1.0,0.0,?,?, 'complete')", (q, math.sqrt(1.0 + (q or 0) ** 2)))
        filled += 1
    return filled


def axis_summary(cur, name):
    rows = cur.execute(
        "select n,alpha,iota,heat_capacity from campaign_bits "
        "where name=? and alpha is not null and iota is not null and heat_capacity is not null "
        "order by n", (name,)).fetchall()
    if not rows:
        return None
    n, a, i, q = rows[-1]
    idx = math.sqrt(a * a + i * i + q * q)
    alphas = [r[1] for r in rows]
    slope = (alphas[-1] - alphas[0]) / (rows[-1][0] - rows[0][0]) if len(rows) > 1 else 0.0
    return {
        "name": name, "level": n, "alpha": a, "iota": i, "q": q,
        "index": idx, "alpha_slope": slope,
        "levels": [r[0] for r in rows],
        "alpha_seq": alphas,
    }


def main():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    filled = fill_aleshin(cur)
    con.commit()
    print("aleshin rows filled", filled)

    names = [
        "grigorchuk", "basilica", "gs3", "hanoi3", "fg", "aleshin",
        "sibling648", "fiber_tower_5gen", "growing_alt_A6_A5",
    ]
    props = {}
    for table, key in (("structural_ledger", "family"),):
        for row in cur.execute(f"select * from {table}"):
            cols = [d[0] for d in cur.description]
            props.setdefault(row[cols.index(key)], {}).update(
                {f"struct_{c}": v for c, v in zip(cols, row) if c != key})
    for row in cur.execute("select * from growth_bridge"):
        cols = [d[0] for d in cur.description]
        props.setdefault(row[cols.index("name")], {}).update(
            {f"gb_{c}": v for c, v in zip(cols, row) if c != "name"})
    for row in cur.execute("select * from conjugacy_growth"):
        cols = [d[0] for d in cur.description]
        props.setdefault(row[cols.index("group_name")], {}).update(
            {f"cg_{c}": v for c, v in zip(cols, row) if c != "group_name"})

    entries = []
    for name in names:
        ax = axis_summary(cur, name)
        if ax is None:
            continue
        ax.update(props.get(name, {}))
        entries.append(ax)
    # exact fixed-tower limits
    limits = cur.execute("select local,d,alpha2,alpha3,alpha_limit from fixed_tower_limits order by local,d").fetchall()
    for local, d, a2, a3, alim in limits:
        nm = f"V{d}_{local}_min"
        ax = axis_summary(cur, nm)
        if ax is None:
            continue
        ax["name"] = f"V{d}({local}_{d})"
        ax["alpha_limit"] = alim
        ax["alpha_slope"] = a3 - a2
        ax["kind"] = "fixed tower"
        ax["word_growth"] = "exponential"
        ax["fp"] = "yes (type F_infinity)"
        ax["fg"] = "yes"
        entries.append(ax)

    NOTE.write_text("# Infinite self-similar group axis map\n\n" +
                    "Deepest complete level per family, with the property ledger.\n\n" +
                    "| family | level | alpha | iota | q | index | alpha trend | word growth | conjugacy growth |\n" +
                    "|---|---:|---:|---:|---:|---:|---:|---|---|\n" +
                    "\n".join(
                        f"| {e['name']} | {e['level']} | {e['alpha']:.4f} | {e['iota']:.4f} | "
                        f"{(e['q'] if e['q'] is not None else float('nan')):.4f} | "
                        f"{(e['index'] if e['index'] is not None else float('nan')):.4f} | "
                        f"{e['alpha_slope']:+.4f} | "
                        f"{e.get('gb_word_growth') or e.get('word_growth') or 'open'} | "
                        f"{e.get('gb_conjugacy_growth') or e.get('conjugacy_growth') or 'open'} |"
                        for e in entries) + "\n")
    con.commit()
    print("map entries", len(entries))
    for e in entries:
        print(f"{e['name']:24} level {e['level']} alpha {e['alpha']:.4f} "
              f"iota {e['iota']:.4f} q {e['q'] if e['q'] is not None else 'NA'} "
              f"index {e['index'] if e['index'] is not None else 'NA'}")


if __name__ == "__main__":
    main()
