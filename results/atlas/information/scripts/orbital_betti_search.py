#!/usr/bin/env python3
"""Search for orbital witnesses beyond the orbital rank.

The atlas orbital signature uses only the rank of the action on pairs.  The
site payload also stores the colored Betti number `ob1` and the colored edge
count.  This script recomputes the orbital comparison with the finer payload
and counts the pairs that the rank misses.
"""

from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data"
DB = OUT / "atlas_info.sqlite"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    payload = defaultdict(dict)
    for r in cur.execute(
        """
        SELECT sl.presentation_id, sl.n, sv.payload
        FROM site_level sl JOIN site_value sv ON sv.id = sl.value_id
        WHERE sl.site = 'orbital'
        """
    ):
        try:
            p = json.loads(r["payload"])
        except Exception:
            continue
        payload[r["presentation_id"]][r["n"]] = (
            p.get("orank"),
            p.get("ob1"),
            p.get("ocolored"),
            p.get("oedges"),
        )

    names = {
        r["id"]: r["name"]
        for r in cur.execute("SELECT id, name FROM presentation")
    }

    pairs = list(
        cur.execute(
            """
            SELECT a, b, orbital, level_growth, cloud, extension, gibbs
            FROM pair
            WHERE orbital = 0 AND level_growth != 2 AND cloud != 2
              AND extension != 2 AND gibbs != 2
            """
        )
    )
    print("decidable pairs with orbital rank agreeing:", len(pairs))

    differ_ob1 = []
    differ_colored = []
    for r in pairs:
        a, b = r["a"], r["b"]
        common = sorted(set(payload[a]) & set(payload[b]))
        if not common:
            continue
        va = tuple(payload[a][n][1] for n in common)
        vb = tuple(payload[b][n][1] for n in common)
        if va != vb:
            differ_ob1.append((names[a], names[b], common, va, vb))
        ca = tuple(payload[a][n][2:] for n in common)
        cb = tuple(payload[b][n][2:] for n in common)
        if ca != cb:
            differ_colored.append((names[a], names[b], common, ca, cb))

    print("orbital rank agrees but ob1 differs:", len(differ_ob1))
    print("orbital rank agrees but colored data differs:", len(differ_colored))
    print("\nFirst 20 ob1 witnesses:")
    for row in differ_ob1[:20]:
        print("  ", row[0], "vs", row[1], "levels", row[2], "ob1", row[3], row[4])

    # Among the ob1 witnesses, how many are unique orbital witnesses?
    unique = []
    for a, b, common, va, vb in differ_ob1:
        # find the pair row again by name
        q = cur.execute(
            """
            SELECT p.level_growth, p.cloud, p.extension, p.gibbs
            FROM pair p
            JOIN presentation pa ON pa.id = p.a
            JOIN presentation pb ON pb.id = p.b
            WHERE pa.name = ? AND pb.name = ?
            """,
            (a, b),
        ).fetchone()
        if q and q["level_growth"] == 0 and q["cloud"] == 0 and q["extension"] == 0 and q["gibbs"] == 0:
            unique.append((a, b, common, va, vb))
    print("\nunique orbital (Betti) witnesses:", len(unique))
    for row in unique[:30]:
        print("  ", row[0], "vs", row[1], "levels", row[2], "ob1", row[3], row[4])

    out = {
        "pairs_with_rank_agreeing": len(pairs),
        "ob1_witnesses": len(differ_ob1),
        "colored_witnesses": len(differ_colored),
        "unique_orbital_betti_witnesses": len(unique),
        "examples": [
            {"a": a, "b": b, "levels": common, "ob1_a": va, "ob1_b": vb}
            for a, b, common, va, vb in differ_ob1[:200]
        ],
        "unique_examples": [
            {"a": a, "b": b, "levels": common, "ob1_a": va, "ob1_b": vb}
            for a, b, common, va, vb in unique[:200]
        ],
    }
    (OUT / "orbital_betti_search.json").write_text(json.dumps(out, indent=2))
    print(f"\nwrote {OUT / 'orbital_betti_search.json'}")


if __name__ == "__main__":
    main()
