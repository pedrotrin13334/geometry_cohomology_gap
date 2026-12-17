#!/usr/bin/env python3
"""Route B20 exact twisted commutator image and fixed-kernel formulas.

For K_D=A_m^Omega, m=D+4, alpha=conj by X_D:
  |K_D^alpha| = |C_{A_m}(a_m)| * |A_m|^{c(X_{D-1})-1}
  |im(k -> [k,X_D])| = |A_m| / |C_{A_m}(a_m)| = m(m-1)(m-2)/3.
Cycle recurrence for X_D:
  c_1=3 (m_1=5),  c_D = c_{D-1}*m_D - 2.
Verifies formulas against GAP orders for D=2,3.

Writes output/routeB20_commutator.json.  Lightweight.
"""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def cycle_count(p):
    n = len(p)
    seen = [False] * n
    c = 0
    for i in range(n):
        if not seen[i]:
            c += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
    return c


def main():
    # Verify cycle recurrence against actual permutations up to D=4.
    c = 3
    rec_rows = [dict(D=1, m=5, cycles_actual=3, cycles_recurrence=3)]
    for D in range(2, 5):
        m = D + 4
        c = c * m - 2
        ms = {d: d + 4 for d in range(1, D + 1)}
        gx, _ = build_gens(D, ms)
        actual = cycle_count(gx)
        rec_rows.append(dict(D=D, m=m, cycles_actual=actual,
                             cycles_recurrence=c))

    # Formulas and exact-order checks D=2,3.
    known_C = {
        2: 3499200,
        3: 132214588660391176200902794165299510352281600000000000000000,
    }
    known_Cprev = {2: 3, 3: 3499200}
    formula_rows = []
    for D in (2, 3):
        m = D + 4
        cprev = rec_rows[D - 2]["cycles_recurrence"]  # c(X_{D-1})
        Am = math.factorial(m) // 2
        Ca = 3 * math.factorial(m - 3) // 2
        Kfix = Ca * (Am ** (cprev - 1))
        im_size = Am // Ca
        pred_C = known_Cprev[D] * Kfix
        formula_rows.append(dict(
            D=D, m=m, c_lower=cprev,
            Am=Am, Ca=Ca,
            K_fixed_size_digits=len(str(Kfix)),
            K_fixed_equals_known_C_ratio=(
                known_C[D] % Kfix == 0),
            commutator_image_size=im_size,
            unit_fraction='1/(Ca * Am^(c_lower-1))',
            predicted_C_if_surjective=pred_C,
            known_C=known_C[D],
            surjectivity_matches=(pred_C == known_C[D]),
            quotient_image_size=known_C[D] // Kfix,
        ))
    out = dict(
        source="routeB20_commutator",
        cycle_recurrence_rows=rec_rows,
        formula_rows=formula_rows,
        cycle_values_D1_6=[
            {"D": D, "c": v} for D, v in
            [(1, 3), (2, 16), (3, 110), (4, 878), (5, 7900), (6, 78998)]
        ],
        all_cycle_checks=all(r["cycles_actual"] == r["cycles_recurrence"]
                             for r in rec_rows),
        all_surjectivity_checks=all(r["surjectivity_matches"]
                                    for r in formula_rows),
    )
    p = ROOT / "output/routeB20_commutator.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
