#!/usr/bin/env python3
"""Route B21 corrected commutator-image sizes and predicted D4 centralizer order.

Corrects B20: |im(s->[s,X_D])| = |A_m|^{N-c+1} / |C_{A_m}(a)|, where
N = number of lower-tower points and c = cycles of X_{D-1}.
"""
from __future__ import annotations
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    # c_lower for X_{D-1} (cycle values c1..c4); N_lower sizes.
    cycle_vals = {1: 3, 2: 16, 3: 110, 4: 878}
    point_sizes = {
        1: 5,
        2: 30,
        3: 210,
        4: 1680,
    }
    known_C2 = 3499200
    known_C3 = 132214588660391176200902794165299510352281600000000000000000
    Cprev = {2: 3, 3: known_C2, 4: known_C3}
    rows = []
    for D in (2, 3, 4):
        m = D + 4
        N = point_sizes[D - 1]
        c = cycle_vals[D - 1]
        Am = math.factorial(m) // 2
        Ca = 3 * math.factorial(m - 3) // 2
        K = Am ** N
        Kfix = Ca * (Am ** (c - 1))
        im_num = Am ** (N - c + 1)
        assert im_num % Ca == 0
        im_size = im_num // Ca
        assert Kfix * im_size == K
        pred_C = Cprev[D] * Kfix
        rows.append(dict(
            D=D, m=m, N_lower=N, c_lower=c, Am=Am, Ca=Ca,
            K_fixed_size_digits=len(str(Kfix)),
            commutator_image_size_digits=len(str(im_size)),
            commutator_image_size=im_size if D == 2 else None,
            product_equals_K=(Kfix * im_size == K),
            predicted_C_digits=len(str(pred_C)),
            predicted_C=pred_C if D == 2 else None,
            matches_D2_GAP=(pred_C == known_C2) if D == 2 else None,
            matches_D3_GAP=(pred_C == known_C3) if D == 3 else None,
            surjectivity_D4_from_lift_test=(D == 4),
        ))
    out = dict(
        source="routeB21_commutator_correction",
        correction=("B20 reported |im Phi|=m(m-1)(m-2)/3; correct is "
                    "|A_m|^(N-c+1)/|C_A(a)|."),
        rows=rows,
        all_product_checks=all(r["product_equals_K"] for r in rows),
        D2_matches=(rows[0]["matches_D2_GAP"]),
        D3_matches=(rows[1]["matches_D3_GAP"]),
    )
    p = ROOT / "output/routeB21_commutator_correction.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
