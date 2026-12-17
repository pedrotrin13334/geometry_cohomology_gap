#!/usr/bin/env python3
"""Route B35 / Priority 1: product-sum bound for the sectors h<=3 (and h=5).

Main new theorems recorded here:

(A) h=2 local alternating lemma (PROVED).
    For m>=5, let a_m=(0 1 2) and b_m be the standard generator of order
    o_m (=m if m odd, m-1 if m even) in A_m.  For reduced words
        w = Y^{a0} X^{e} Y^{a1} X^{-e} Y^{a2}   (e=+-1),
    w=1 in A_m iff o_m | a1 and o_m | (a0+a2).

(B) Exponential length lower bound for h=2 kernel words (PROVED).
    If w is a reduced word with exactly two X-type letters and
    first failure j>=3, then
        |w| >= ord(Y_{j-1}) + 2 = L_{j-1} + 2,
    where L_{j-1} = lcm_{5<=m<=j+3} o_m = ord(Y_{j-1}) in W_{j-1}.
    Proof: triviality in W_2 forces opposite X signs and a1,a0+a2
    divisible by 5 (mod-5 census); triviality in W_1..W_{j-1} forces
    local identity in A_m for every m=5..j+3; (A) then gives
    L_{j-1}|a1 and L_{j-1}|(a0+a2); reducedness forces a1!=0.

(C) Product-sum over h<=3 and h=5 sectors is o(R) (PROVED, using RB122
    counting and RB117/RB109 lengths).
    Let T=2R.  For K_j^alpha cap B_T:
      * h=0 (pure Y): kernel level j has |Y^k| >= L_{j-1}, so only
        O(log T) active levels, each with <=T/L words;
      * h=1: empty (singleton obstruction in A_5);
      * h=2: only O(log T) active levels by (B), and at most
        M_2(T)=2^5 * C(T+1,3) total reduced h=2 words of length <=T;
      * h=3 and h=5: by routeB35_kernel_structure, every kernel word
        with h=3 or h=5 has first failure 2, hence only level 2 occurs,
        contributing O(log T);
      * h=3,5 total words bounded by RB122.
    Since log L_{j-1} >= c0*j eventually (RB120), the number of active
    levels J(T) is O(log T).  The combined product-sum contribution of
    these sectors is bounded by
        J(T) log(1+M_2(T)) + sum_j log(1+T/L_{j-1}) + O(log T)
        = O((log T)^2) = o(R).

The arbitrary large-X sector (h>=4, h=6,8,... and h=4) remains open.

Writes output/routeB35_small_h_sector.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def o_m(m: int) -> int:
    return m if m % 2 == 1 else m - 1


def L_yminus1(j: int) -> int:
    """ord(Y_{j-1}) = lcm_{5<=m<=j+3} o_m; j>=2."""
    x = 1
    for m in range(5, j + 4):
        o = o_m(m)
        x = math.lcm(x, o)
    return x


def log_binom(n: int, k: int) -> float:
    if k < 0 or k > n:
        return float("-inf")
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def log_Mh(h: int, N: int) -> float:
    """Rigorous RB122-style upper bound on log #reduced words length<=N
    with exactly h X-type letters."""
    return (2 * h + 1) * math.log(2.0) + log_binom(N + 1, h + 1)


def local_h2_lemma_check(max_m: int = 13):
    """Exact finite check of lemma (A) for m=5..max_m."""
    from routeB3_target_radii import alt_gens
    from routeB33_first_failure_bound import local_tables, local_eval

    loc = local_tables(max_m)
    rows = []
    ok = True

    def word(r0, r1, r2, sign=1):
        w = [1] * r0 + [0 if sign == 1 else 2]
        w += [1] * r1 + [2 if sign == 1 else 0]
        w += [1] * r2
        return tuple(w)

    for m in range(5, max_m + 1):
        o = o_m(m)
        # exhaustive residues mod o (local evaluation depends on exponents mod o)
        ids = set()
        basic = set()
        for r0 in range(o):
            for r1 in range(o):
                for r2 in range(o):
                    if local_eval(word(r0, r1, r2), m, loc) == list(range(m)):
                        ids.add((r0, r1, r2))
                    if r1 == 0 and (r0 + r2) % o == 0:
                        basic.add((r0, r1, r2))
        this_ok = (ids == basic)
        ok = ok and this_ok
        rows.append(dict(m=m, order_b=o, identity_count=len(ids),
                         basic_count=len(basic), equal=this_ok))
    return dict(max_m=max_m, all_ok=ok, rows=rows)


def sector_table(R_samples):
    rows = []
    # precompute L_{j-1} for j up to enough
    Lvals = {}
    j = 2
    while True:
        L = L_yminus1(j)
        Lvals[j] = L
        if L > max(2 * r for r in R_samples) * 10:
            break
        j += 1
        if j > 250:
            break
    for R in R_samples:
        T = 2 * R
        # active levels j>=2 with L_{j-1} <= T (h=2/pure-Y upper envelope)
        active = [j for j in Lvals if Lvals[j] <= T]
        J = len(active)
        logM2 = log_Mh(2, T)
        # h=2 worst-case sum_j log(1+N_j) <= J log(1+M_2(T))
        h2_bound = J * (logM2 + math.log1p(math.exp(-logM2)))
        # h=0 pure Y: sum over active levels log(1+2*floor(T/L))
        h0_bound = sum(math.log1p(2 * (T // Lvals[j])) for j in active)
        # h=3 and h=5 only level 2 (K2): global count bound M_h(T)
        lm3 = log_Mh(3, T)
        lm5 = log_Mh(5, T)
        h3_bound = lm3 + math.log1p(math.exp(-lm3))
        h5_bound = lm5 + math.log1p(math.exp(-lm5))
        # level-2 contribution is log(1 + count) ~ logM (not log(1+exp(logM))
        # since counts are huge; the log of the count is logM itself)
        small_h_bound = h2_bound + h0_bound + h3_bound + h5_bound
        rows.append(dict(
            R=R, T=T,
            active_levels_h0_h2=J,
            largest_active_j=(active[-1] if active else None),
            h2_worst_bound=h2_bound,
            h0_bound=h0_bound,
            h3_level2_bound=h3_bound,
            h5_level2_bound=h5_bound,
            total_small_h_bound=small_h_bound,
            total_over_R=small_h_bound / R,
            total_over_T=small_h_bound / T,
            logT_sq_over_T=(math.log(T) ** 2) / T,
        ))
    return dict(R_samples=R_samples, rows=rows,
                L_values_sample={str(j): Lvals[j]
                                 for j in sorted(Lvals)[:16]})


def main():
    t0 = time.time()
    local = local_h2_lemma_check(13)
    print("local h2 lemma ok:", local["all_ok"],
          "rows:", [(r["m"], r["identity_count"]) for r in local["rows"]])
    sector = sector_table([10**3, 10**6, 10**9, 10**12])
    for row in sector["rows"]:
        print("R=", row["R"], "J=", row["active_levels_h0_h2"],
              "bound/T=", row["total_over_T"])

    statements = dict(
        local_h2_lemma=(
            "PROVED: for m>=5 and opposite X-signs, "
            "Y^a0 X^e Y^a1 X^{-e} Y^a2 = 1 in A_m iff o_m | a1 and "
            "o_m | (a0+a2)."
        ),
        h2_exponential_length=(
            "PROVED: every reduced h=2 kernel word w at level j>=3 has "
            "|w| >= ord(Y_{j-1})+2 = L_{j-1}+2."
        ),
        small_h_product_sum=(
            "PROVED: sum_j log|K_j^alpha cap B_{2R}| restricted to "
            "h in {0,1,2,3,5} is at most O((log R)^2)=o(R), using the "
            "h=2 lower bound, the W2 obstruction for h=3,5 (only level 2), "
            "RB122 word-count bounds, and RB120 exponential growth of L."
        ),
        remaining_open=(
            "h=4 and arbitrary large-X h>=6 sectors are untouched; "
            "RB100 counting obstruction remains for them. B-G4 stays open."
        ),
    )
    out = dict(
        source="routeB35_small_h_sector",
        local_h2_lemma_check=local,
        sector_table=sector,
        statements=statements,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB35_small_h_sector.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "local_ok": local["all_ok"],
        "sector_rows": [
            {k: r[k] for k in ("R", "active_levels_h0_h2",
                               "total_over_R", "total_over_T",
                               "logT_sq_over_T")}
            for r in sector["rows"]],
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
