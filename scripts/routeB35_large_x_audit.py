#!/usr/bin/env python3
"""Route B35 / Priority 1 audit: status of arbitrary large-X K_j^alpha.

Computes exact reduced-word DP at length 14 broken down by h = number of
X-type letters and Y-exponent e, showing the large-X mass:
  * h<=3 is a vanishing fraction at L=14;
  * exponent-zero candidates (RB100 obstruction) are overwhelmingly at
    h>=4;
reloads the small-h product-sum bound from routeB35_small_h_sector and
records the remaining open frontier (h=4 and h>=6).

Writes output/routeB35_large_x_audit.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB32_law18 import INV


def reduced_dp_by_h(Lmax: int = 14):
    # state: (last symbol or 4, h, e) -> count
    dp = {(4, 0, 0): 1}
    rows = []
    for L in range(1, Lmax + 1):
        ndp = defaultdict(int)
        for (last, h, e), cnt in dp.items():
            for c in range(4):
                if last != 4 and INV[last] == c:
                    continue
                nh = h + (1 if c in (0, 2) else 0)
                ne = e + (1 if c == 1 else (-1 if c == 3 else 0))
                ndp[(c, nh, ne)] += cnt
        dp = ndp
        total = sum(dp.values())
        by_h = defaultdict(int)
        e0_by_h = defaultdict(int)
        for (last, h, e), cnt in dp.items():
            by_h[h] += cnt
            if e == 0:
                e0_by_h[h] += cnt
        rows.append(dict(
            length=L, total=total,
            by_h={str(k): v for k, v in sorted(by_h.items())},
            e0_by_h={str(k): v for k, v in sorted(e0_by_h.items())},
            e0_total=sum(e0_by_h.values()),
        ))
    return rows


def main():
    t0 = time.time()
    rows = reduced_dp_by_h(14)
    last = rows[-1]
    total = last["total"]
    hle3 = sum(last["by_h"].get(str(h), 0) for h in (0, 1, 2, 3))
    hge4 = total - hle3
    e0 = last["e0_total"]
    e0_hle3 = sum(last["e0_by_h"].get(str(h), 0) for h in (0, 1, 2, 3))
    e0_hge4 = e0 - e0_hle3

    small = json.loads(
        (ROOT / "output" / "routeB35_small_h_sector.json").read_text())

    summary = dict(
        length=14,
        total_reduced=total,
        by_h=last["by_h"],
        fraction_h_le_3=round(hle3 / total, 10),
        fraction_h_ge_4=round(hge4 / total, 10),
        y_exp_zero_total=e0,
        y_exp_zero_fraction=round(e0 / total, 10),
        y_exp_zero_h_le_3=e0_hle3,
        y_exp_zero_h_ge_4=e0_hge4,
        y_exp_zero_fraction_with_h_ge_4=round(e0_hge4 / e0, 10),
    )

    statements = dict(
        resolved_small_h=(
            "PROVED sectors with product-sum o(R): h=0,1,2,3 and h=5; see "
            "routeB35_small_h_sector (O((log R)^2)). h=3 and h=5 vanish "
            "for levels j>=3 by routeB35_kernel_structure."
        ),
        remaining_open=(
            "Arbitrary large-X sector h>=4 (including h=4 and h>=6) has "
            "no subexponential or cR upper bound. At L=14, h>=4 accounts "
            "for about 99.95% of reduced words; exponent-zero RB100 "
            "candidates are almost all at h>=4. Concrete structure known: "
            "h=4 W3-trivial words have length >=39; h=6 has 4,420 mod-5 "
            "W2-trivial residue patterns. Constructing a genuinely "
            "exponential K_j^alpha family or proving an upper/product "
            "bound remains GOAL (B-G4)."
        ),
    )

    out = dict(
        source="routeB35_large_x_audit",
        dp_summary=summary,
        dp_rows=rows,
        small_h_product_sum=sector_rows_to_brief(small),
        statements=statements,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB35_large_x_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "summary": summary,
        "seconds": out["seconds"],
    }, indent=1))


def sector_rows_to_brief(small):
    rows = small.get("sector_table", {}).get("rows", [])
    return [dict(R=r["R"], total_over_T=r["total_over_T"],
                 total_over_R=r["total_over_R"],
                 active_levels=r["active_levels_h0_h2"]) for r in rows]


if __name__ == "__main__":
    main()
