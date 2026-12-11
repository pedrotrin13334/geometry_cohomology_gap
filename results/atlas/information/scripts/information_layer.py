#!/usr/bin/env python3
"""Compute the Paper B information quantities from the atlas level table.

The atlas stores the centralizer spectrum as `c:m` with m the number of
elements of centralizer size c.  For a finite group G of order N:

  class entropy       H_cl(G) = - sum_C (|C|/N) log2(|C|/N)
  expected defect     E[D(g)] = (1/N) sum_g log2 |[g]|
  class information   log2 k(G)

For each class, |C| = N/c and p_C = 1/c, so

  H_cl(G) = (1/N) sum_c m_c log2 c
  E[D]    = log2 N - H_cl(G)

The script also parses the level_growth, orbital and gibbs signatures.
"""

from __future__ import annotations

import json
import math
import re
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent.parent / "atlas.sqlite"
OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)


def parse_spectrum(s: str | None):
    """Return list of (centralizer_size, element_count)."""
    if not s or s == "-":
        return []
    out = []
    for part in s.split(";"):
        part = part.strip()
        if not part:
            continue
        c, m = part.split(":")
        out.append((int(c), int(m)))
    return out


def parse_sig_levels(s: str | None):
    """Split a site signature `n:payload;n:payload` into {n: payload}."""
    if not s:
        return {}
    out = {}
    for part in s.split(";"):
        if ":" not in part:
            continue
        n, payload = part.split(":", 1)
        try:
            out[int(n)] = payload
        except ValueError:
            continue
    return out


def parse_growth(payload: str):
    # o4194304k619
    mo = re.search(r"o(\d+)", payload)
    mk = re.search(r"k(\d+)", payload)
    order = int(mo.group(1)) if mo else None
    classes = int(mk.group(1)) if mk else None
    return order, classes


def parse_orbital(payload: str):
    # r6
    mo = re.search(r"r(\d+)", payload)
    return int(mo.group(1)) if mo else None


def parse_gibbs(payload: str):
    # m3;t2.8042037;e1.58496244;b0.1
    out = {}
    for part in payload.split(";"):
        if len(part) < 2:
            continue
        key, val = part[0], part[1:]
        try:
            out[key] = float(val)
        except ValueError:
            out[key] = val
    return out


def parse_extension(payload: str):
    # a2,2,2d32768z2
    ma = re.search(r"a([0-9,]+)", payload)
    md = re.search(r"d(\d+)", payload)
    mz = re.search(r"z(\d+)", payload)
    abelian = [int(x) for x in ma.group(1).split(",")] if ma else []
    derived2 = int(md.group(1)) if md else None
    center = int(mz.group(1)) if mz else None
    return abelian, derived2, center


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    presentations = {
        r["id"]: dict(r)
        for r in cur.execute(
            "SELECT id, name, family, params, source, degree, n_levels FROM presentation"
        )
    }

    summaries = {}
    for r in cur.execute(
        "SELECT presentation_id, site, signature FROM site_summary"
    ):
        summaries.setdefault(r["presentation_id"], {})[r["site"]] = r["signature"]

    levels = list(
        cur.execute(
            "SELECT presentation_id, n, order_text, order_bits, classes, spectrum, status "
            "FROM level ORDER BY presentation_id, n"
        )
    )

    rows = []
    for r in levels:
        pid = r["presentation_id"]
        p = presentations[pid]
        n = r["n"]
        order = None
        if r["order_text"] and r["order_text"] not in ("-", ""):
            try:
                order = int(r["order_text"])
            except ValueError:
                order = None
        if order is None and r["order_bits"] is not None:
            order = None  # order_bits is log2 order, keep separate

        spec = parse_spectrum(r["spectrum"])
        N = sum(m for c, m in spec)
        if N == 0 and order:
            N = order
        h_cl = None
        e_def = None
        if N > 0 and spec:
            s = sum(m * math.log2(c) for c, m in spec)
            h_cl = s / N
            e_def = math.log2(N) - h_cl

        classes = r["classes"] if r["classes"] else 0
        k_info = math.log2(classes) if classes > 0 else None
        alpha = None
        if classes > 0 and order and order > 1:
            alpha = math.log(classes) / math.log(order)

        sigs = summaries.get(pid, {})
        gl = parse_sig_levels(sigs.get("level_growth"))
        orb = parse_sig_levels(sigs.get("orbital"))
        gib = parse_sig_levels(sigs.get("gibbs"))
        ext = parse_sig_levels(sigs.get("extension"))

        orb_rank = parse_orbital(orb.get(n, "")) if orb.get(n) else None
        orb_info = math.log2(orb_rank) if orb_rank and orb_rank > 0 else None
        g = parse_gibbs(gib.get(n, "")) if gib.get(n) else {}
        ab, d2, z = parse_extension(ext.get(n, "")) if ext.get(n) else ([], None, None)

        rows.append(
            {
                "presentation_id": pid,
                "name": p["name"],
                "family": p["family"],
                "source": p["source"],
                "degree": p["degree"],
                "n": n,
                "order": order,
                "log2_order": (math.log2(order) if order else None),
                "classes": classes,
                "class_information": k_info,
                "class_entropy": h_cl,
                "expected_defect": e_def,
                "alpha": alpha,
                "orbital_rank": orb_rank,
                "orbital_information": orb_info,
                "barcode_entropy": g.get("b"),
                "total_persistence": g.get("t"),
                "gibbs_e": g.get("e"),
                "extension_abelian": ",".join(str(x) for x in ab),
                "extension_derived2": d2,
                "extension_center": z,
                "status": r["status"],
            }
        )

    # TSV
    cols = list(rows[0].keys()) if rows else []
    tsv = OUT / "information_level.tsv"
    with tsv.open("w") as f:
        f.write("\t".join(cols) + "\n")
        for row in rows:
            f.write("\t".join("" if row[c] is None else str(row[c]) for c in cols) + "\n")

    # Summary per presentation: last complete level with data
    by_pres = {}
    for row in rows:
        if row["class_entropy"] is None:
            continue
        by_pres.setdefault(row["name"], []).append(row)
    summary = {}
    for name, rs in by_pres.items():
        rs.sort(key=lambda x: x["n"])
        first, last = rs[0], rs[-1]
        summary[name] = {
            "family": last["family"],
            "source": last["source"],
            "degree": last["degree"],
            "n_first": first["n"],
            "n_last": last["n"],
            "log2_order_first": first["log2_order"],
            "log2_order_last": last["log2_order"],
            "class_entropy_first": first["class_entropy"],
            "class_entropy_last": last["class_entropy"],
            "expected_defect_first": first["expected_defect"],
            "expected_defect_last": last["expected_defect"],
            "alpha_first": first["alpha"],
            "alpha_last": last["alpha"],
        }

    (OUT / "information_summary.json").write_text(json.dumps(summary, indent=2))

    print(f"rows: {len(rows)}")
    print(f"presentations with spectrum: {len(summary)}")
    print(f"wrote {tsv}")
    print(f"wrote {OUT / 'information_summary.json'}")

    # A few sanity checks
    for name in ["grig012", "basilica", "hanoi3", "gs3", "fg"]:
        if name in summary:
            s = summary[name]
            print(
                name,
                "n", s["n_first"], "->", s["n_last"],
                "H_cl", round(s["class_entropy_last"], 4),
                "E[D]", round(s["expected_defect_last"], 4),
                "alpha", round(s["alpha_last"], 4) if s["alpha_last"] else None,
            )


if __name__ == "__main__":
    main()
