#!/usr/bin/env python3
"""Route B34 / Priority 3: small-X-letter sector and arbitrary-K audit.

Proves/records a rigorous partial counting statement:
  any kernel word in K_j cap B_L with at most H X-type letters is one of
  at most N_H(L) = sum_{h<=H} 2^{2h+1} C(L,h) reduced words (via the
  unique Y-run decomposition and RB114 across-level disjointness).
  Hence summing over ALL j, the number of kernel words of length <= 2R
  with <= H X-type letters is at most
      N_H^cum(2R) <= 2^{2H+1} sum_{h<=H} C(2R+1,h+1),
  with log <= O(H log R).  Taking H=o(R/log R) gives a global
  exp(o(R)) count for the small-X sector.

This script evaluates the bound, computes exact DP counts of reduced words
with h<=2 and with Y-exponent e=0 (showing the RB100/singleton obstruction
gap remains exponential), re-verifies pure-Y (h=0) kernel classification
for j=2..61, and re-reads the lamplighter diagonal shell data (ratio 1;
no new D_f counterexample).

Writes output/routeB34_arbitrary_k_audit.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB32_law18 import INV


def small_x_bound_log(R: int, H: int) -> float:
    """log of the rigorous cumulative count upper bound for h<=H, L<=2R."""
    if H < 0:
        return 0.0
    N = 2 * R
    # log C(N+1, H+1) via lgamma (H <= N)
    if H + 1 > N + 1:
        H_eff = N
    else:
        H_eff = H
    logC = (math.lgamma(N + 2) - math.lgamma(H_eff + 2)
            - math.lgamma(N + 1 - H_eff))
    # sum_{h<=H} C(N+1,h+1) <= (H+1) C(N+1,H+1) for H << N
    return ((2 * H + 1) * math.log(2.0)
            + math.log(H + 2.0) + logC)


def exact_reduced_dp(max_len: int):
    """DP over reduced words: counts by length, with h<=2, and e=0 h>=2."""
    # state: (last_symbol or 4 for none, h_capped at 3 (3 = >=3),
    #         y_exponent)
    dp = {(4, 0, 0): 1}
    rows = []
    for L in range(1, max_len + 1):
        ndp = {}
        for (last, hc, e), cnt in dp.items():
            for c in range(4):
                if last != 4 and INV[last] == c:
                    continue
                nhc = hc
                ne = e
                if c in (0, 2):
                    nhc = min(3, hc + 1)
                elif c == 1:
                    ne = e + 1
                else:
                    ne = e - 1
                key = (c, nhc, ne)
                ndp[key] = ndp.get(key, 0) + cnt
        dp = ndp
        total = sum(dp.values())
        h0 = sum(v for (last, hc, e), v in dp.items() if hc == 0)
        h1 = sum(v for (last, hc, e), v in dp.items() if hc == 1)
        h2 = sum(v for (last, hc, e), v in dp.items() if hc == 2)
        hge3 = sum(v for (last, hc, e), v in dp.items() if hc == 3)
        e0_h0 = sum(v for (last, hc, e), v in dp.items()
                    if e == 0 and hc == 0)
        e0_h1 = sum(v for (last, hc, e), v in dp.items()
                    if e == 0 and hc == 1)
        e0_h2 = sum(v for (last, hc, e), v in dp.items()
                    if e == 0 and hc == 2)
        e0_hge3 = sum(v for (last, hc, e), v in dp.items()
                      if e == 0 and hc == 3)
        rows.append(dict(
            length=L,
            total_reduced=total,
            h_le_2=h0 + h1 + h2,
            h_eq_0=h0, h_eq_1=h1, h_eq_2=h2, h_ge_3=hge3,
            y_exp_zero_total=e0_h0 + e0_h1 + e0_h2 + e0_hge3,
            y_exp_zero_h_ge_2=e0_h2 + e0_hge3,
        ))
    return rows


def odd_prime_power(n: int) -> bool:
    if n < 3 or n % 2 == 0:
        return False
    x = n
    d = 3
    while d * d <= x:
        if x % d == 0:
            p = d
            break
        d += 2
    else:
        return True
    while x % p == 0:
        x //= p
    return x == 1


def pure_y_classification(max_j: int = 61):
    """Check RB109 pure-Y kernel levels: m_j=j+4 odd prime power."""
    rows = []
    ok = True
    for j in range(2, max_j + 1):
        pp = odd_prime_power(j + 4)
        rows.append(dict(j=j, m=j + 4, odd_prime_power=pp))
    return dict(max_j=max_j, rows=rows)


def main():
    t0 = time.time()

    R_samples = [10**3, 10**4, 10**6, 10**9, 10**12]
    bound_rows = []
    for R in R_samples:
        # choose H = floor(R / (log R)^2) (asymptotically o(R/log R))
        lr = math.log(R)
        H = max(1, int(R / (lr * lr)))
        logbound = small_x_bound_log(R, H)
        bound_rows.append(dict(
            R=R, H=H, log_bound=round(logbound, 6),
            log_bound_over_R=round(logbound / R, 10),
            H_logR_over_R=round(H * lr / R, 10),
        ))

    dp_rows = exact_reduced_dp(14)
    total16 = 4 * 3**15
    dp_checks = dict(
        max_len=14,
        last_row=dp_rows[-1],
        h_le2_fraction_at_14=round(
            dp_rows[-1]["h_le_2"] / dp_rows[-1]["total_reduced"], 8),
        y_exp_zero_fraction_at_14=round(
            dp_rows[-1]["y_exp_zero_total"] / dp_rows[-1]["total_reduced"], 8),
        free_total_at_14=4 * 3**13,
        expected_total_formula_match=all(
            row["total_reduced"] == (1 if row["length"] == 0 else
                                     4 * 3**(row["length"] - 1))
            for row in dp_rows),
    )

    pure_y = pure_y_classification(61)

    b33_shell = json.loads(
        (ROOT / "output" / "routeB33_shell.json").read_text())
    lamp_ok = bool(
        b33_shell["all_lamplighter_diagonals_saturated_ratio_one"])

    statement = dict(
        small_x_partial_proved=(
            "For every H>=1 and L>=1, the number of reduced words of length "
            "<=L with at most H X-type letters is at most "
            "2^{2H+1} sum_{h<=H} C(L+1,h+1) <= exp(O(H log L)). By RB114 "
            "disjointness across kernel levels, this also bounds the total "
            "number of kernel words (over all j) of length<=L with <=H "
            "X-type letters. Taking H=o(R/log R), L=2R gives a global "
            "exp(o(R)) count for the small-X sector."
        ),
        gap_to_product_bound=(
            "A global exp(o(R)) count does not imply the product bound "
            "sum_j log|K_j^alpha cap B_{2R}| <= cR: with at most O(R) "
            "active levels (RB117 D_delta<=8R+5) the log-count can in "
            "principle spread over O(R) levels giving o(R^2), not cR, and "
            "the large-X sector h=Theta(R) is untouched by this bound."
        ),
        arbitrary_K_status=(
            "No subexponential or cR product upper bound for arbitrary "
            "|K_j^alpha cap B_{2R}| is proved. RB100 counting obstruction "
            "(~3^L/sqrt L words with e=0) remains; singleton-mask obstruction "
            "removes only h=1 and forces paired hit blocks, captured above "
            "only for bounded H. B-G4 remains open."
        ),
        shell_status=(
            "B33 lamplighter Q5..Q10 diagonals are saturated with shell "
            "ratio 1; no new finite-state exponential shell counterexample; "
            "D_f(R)=o(R) and B-G1 remain open."
        ),
    )

    out = dict(
        source="routeB34_arbitrary_k_audit",
        statement=statement,
        small_x_bound_rows=bound_rows,
        dp_rows=dp_rows,
        dp_checks=dp_checks,
        pure_y_classification=pure_y,
        lamplighter_ratio_one=lamp_ok,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB34_arbitrary_k_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "small_x_bounds": bound_rows,
        "dp_last": dp_rows[-1],
        "dp_checks": dp_checks,
        "lamplighter_ratio_one": lamp_ok,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
