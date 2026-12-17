#!/usr/bin/env python3
"""Route B31: growth of the RB108 relator-split family and small checks.

Writes output/routeB31_rb108_growth.json.  All computations are finite and
light: exact permutation checks at W_3, W_4, W_5; a degree 151200 orbit check
at j=7 (using W_6 only, never building W_7); and small local A_m commutators.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens, build_gens, cycles_of_list


def ord_y_lower(j: int) -> int:
    """L = ord(Y_{j-1}) = lcm of o_m for 5 <= m <= j+3."""
    L = 1
    for m in range(5, j + 4):
        o = m if m % 2 == 1 else m - 1
        L = math.lcm(L, o)
    return L


def prime_power_factorization(m: int):
    """Return (p, a) if m is an odd prime power, else None."""
    if m < 2 or m % 2 == 0:
        return None
    n = m
    p = None
    for q in range(3, int(math.isqrt(n)) + 1, 2):
        if n % q == 0:
            p = q
            break
    if p is None:
        return (m, 1)
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    if n == 1:
        return (p, a)
    return None


def perm_compose(p, q):
    """Apply p first, then q."""
    return [q[p[i]] for i in range(len(p))]


def perm_inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return r


def perm_power_cycle(p, e):
    n = len(p)
    r = [0] * n
    for c in cycles_of_list(p):
        l = len(c)
        sh = e % l
        for idx, x in enumerate(c):
            r[x] = c[(idx + sh) % l]
    return r


def perm_cycle_type(p):
    return tuple(sorted(len(c) for c in cycles_of_list(p)))


def perm_order(p):
    o = 1
    for c in cycles_of_list(p):
        o = math.lcm(o, len(c))
    return o


def local_commutator(m: int, L: int):
    a, b = alt_gens(m)
    # a^{-1} b^{-L} a b^L; cycle type/order are unchanged by inverse/conj.
    g = perm_compose(
        perm_compose(perm_compose(perm_inv(a), perm_power_cycle(b, -L)), a),
        perm_power_cycle(b, L),
    )
    return perm_cycle_type(g), perm_order(g), g


def direct_small_level(j: int):
    """Exact check of Y_j^L and RB108 splits in W_j for j=3,4,5."""
    ms = {d: d + 4 for d in range(1, j + 1)}
    gx, gy = build_gens(j, ms)
    N = len(gx)
    m = ms[j]
    nlow = N // m
    X = np.array(gx, dtype=np.uint32)
    Y = np.array(gy, dtype=np.uint32)
    Xi = np.argsort(X).astype(np.uint32)
    Yi = np.argsort(Y).astype(np.uint32)
    ident = np.arange(N, dtype=np.uint32)
    L = ord_y_lower(j)

    # Y_j^L is the constant-section kernel element if ord(b_m) does not divide L.
    qY = ident.copy()
    for _ in range(L):
        qY = qY[Y]
    y_power_nontrivial = bool(not np.array_equal(qY, ident))

    nonzero_count = 0
    distinct = {}
    alpha_rows = []
    max_support_nontriv = 0
    for a in range(L):
        for e in (1, -1):
            q = ident.copy()
            for _ in range(a):
                q = q[Y]
            q = q[X if e == 1 else Xi]
            for _ in range(L):
                q = q[Yi]
            q = q[Xi if e == 1 else X]
            for _ in range(L - a):
                q = q[Y]
            proj = (q.reshape(nlow, m)[:, 0] // m).astype(np.uint32)
            p0 = (ident.reshape(nlow, m)[:, 0] // m).astype(np.uint32)
            assert np.array_equal(proj, p0)
            if np.array_equal(q, ident):
                continue
            nonzero_count += 1
            key = q.tobytes()
            distinct.setdefault(key, []).append((a, e))
            bps = [tuple(int(q[u * m + k] - u * m) for k in range(m))
                   for u in range(nlow)]
            nz = [u for u, bp in enumerate(bps)
                  if bp != tuple(range(m))]
            max_support_nontriv = max(max_support_nontriv, len(nz))
            if np.array_equal(q[X], X[q]):
                alpha_rows.append(dict(
                    a=a, e=e, support_size=len(nz), support_blocks=nz,
                    local_cycle_type=perm_cycle_type(bps[nz[0]]) if nz else None,
                ))
    return dict(
        j=j,
        L=L,
        pair_count=2 * L,
        nontrivial_kernel_count=nonzero_count,
        distinct_element_count=len(distinct),
        collision_count=sum(len(v) - 1 for v in distinct.values()),
        alpha_commuting_count=len(alpha_rows),
        alpha_distinct_support_count=len(set(
            tuple(r["support_blocks"]) for r in alpha_rows)),
        alpha_all_support_one=all(r["support_size"] == 1 for r in alpha_rows)
        if alpha_rows else None,
        alpha_sample=alpha_rows[:4],
        max_support_nontrivial=max_support_nontriv,
        Y_j_power_L_nontrivial=y_power_nontrivial,
        word_length=2 * L + 2,
        base_M=3 ** (j - 1),
    )


def j7_orbit_check():
    """Check the two Y_6-orbits controlling the j=7 RB108 splits.

    Uses build_gens(6, ...) of degree 151200; W_7 (degree 1663200) is never
    constructed.
    """
    j = 7
    D = j - 1
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    X = np.array(gx, dtype=np.uint32)
    Y = np.array(gy, dtype=np.uint32)
    L = ord_y_lower(j)  # 315

    v1 = int(X[0])
    v2 = 0
    orbits = []
    for v in (v1, v2):
        orb = []
        u = v
        for _ in range(L):
            orb.append(u)
            u = int(Y[u])
        orbits.append((orb, u))
    o1, end1 = orbits[0]
    o2, end2 = orbits[1]
    s1, s2 = set(o1), set(o2)
    fixed1 = sum(1 for u in o1 if X[u] == u)
    fixed2 = sum(1 for u in o2 if X[u] == u)
    return dict(
        j=j,
        degree_checked=N,
        L=L,
        v_plus_X_of_zero=v1,
        v_minus_zero=v2,
        orbit_lengths=[len(s1), len(s2)],
        orbit_returns=[end1, end2],
        orbit_intersection=len(s1 & s2),
        fixed_points_in_orbit1=fixed1,
        fixed_points_in_orbit2=fixed2,
        predicted_commuting_alpha_count=fixed1 + fixed2,
        predicted_distinct_supports=(fixed1 + fixed2)
        if len(s1 & s2) == 0 else None,
    )


def template_contributions(R_values, pp_rows):
    """Upper/lower log-count contributions of RB108 template subgroups."""
    out = []
    for R in R_values:
        lower_logs = []
        upper_logs = []
        active = []
        for r in pp_rows:
            L = r["L"]
            G = r["split_word_length"]
            if G > R:
                continue
            k = R // G
            c_low = (2 * L) // 5
            # Lower: subsets of at most k among c_low independent fixed points.
            imax = min(k, c_low)
            logs = [math.lgamma(c_low + 1) - math.lgamma(i + 1)
                    - math.lgamma(c_low - i + 1) for i in range(imax + 1)]
            mx = max(logs)
            low_log = mx + math.log(sum(math.exp(x - mx) for x in logs))
            m = r["m"]
            # Subgroup generated by <=2L coordinate elements in A_m.
            group_bound = 2 * L * math.log(math.factorial(m) / 2)
            seq_bound = k * math.log(4 * L + 1)
            up_log = min(group_bound, seq_bound)
            lower_logs.append(low_log)
            upper_logs.append(up_log)
            active.append(dict(j=r["j"], L=L, G=G, k=k,
                               lower_log=round(low_log, 4),
                               upper_log=round(up_log, 4)))
        out.append(dict(
            R=R,
            active_levels=active,
            sum_lower_log=round(sum(lower_logs), 4),
            sum_upper_log=round(sum(upper_logs), 4),
            sum_upper_over_R=round(sum(upper_logs) / R, 6),
        ))
    return out


def main():
    t0 = time.time()

    # 1. Arithmetic table j=2..61
    arith = []
    pp_rows = []
    for j in range(2, 62):
        m = j + 4
        L = ord_y_lower(j)
        o_m = m if m % 2 == 1 else m - 1
        pp = prime_power_factorization(m)
        nontriv = (L % o_m != 0)
        M = 3 ** (j - 1)
        row = dict(
            j=j, m=m, ord_b_m=o_m,
            prime_power=pp is not None,
            prime_power_base=pp[0] if pp else None,
            prime_power_exp=pp[1] if pp else None,
            L=L,
            L_mod_ord_b=L % o_m,
            Y_split_nontrivial=nontriv,
            g_upper=L,
            split_word_length=2 * L + 2,
            base_M=M,
            full_kernel_shorter_than_M=(L < M),
            alpha_shorter_than_M=(2 * L + 2 < M),
        )
        arith.append(row)
        if nontriv:
            pp_rows.append(row)

    # 2. Exact small-level permutation checks
    small = [direct_small_level(j) for j in (3, 4, 5)]

    # 3. j=7 orbit check (W_6 only)
    orbit7 = j7_orbit_check()

    # 4. Local commutator cycle type/order at tested nontrivial levels
    local_table = []
    for r in pp_rows:
        if r["m"] <= 39:
            ct, od, _ = local_commutator(r["m"], r["L"])
            local_table.append(dict(
                j=r["j"], m=r["m"], L_mod_ord=r["L_mod_ord_b"],
                cycle_type=list(ct), order=od,
            ))

    # 5. Lower/upper template log contributions at sample radii
    sample_R = [100, 1000, 10000, 100000]
    templ = template_contributions(sample_R, pp_rows)

    # 6. Trigger comparison table for D_delta / D_f lower bounds
    triggers = []
    for r in pp_rows:
        if r["j"] > 31:
            continue
        j, L = r["j"], r["L"]
        R_delta = (L + 1) // 2  # L <= 2 R_delta
        base_delta = 1 + int(math.floor(math.log(2 * R_delta, 3)))
        R_class = L
        base_class = 1 + int(math.floor(math.log(R_class, 3)))
        triggers.append(dict(
            j=j, L=L,
            R_delta_trigger=R_delta,
            base_D_delta_lower_at_trigger=base_delta,
            prime_power_D_delta_lower=base_delta > 0
            and max(base_delta, j),
            base_D_f_lower_at_trigger=base_class,
            prime_power_D_f_lower=max(base_class, j),
        ))

    out = dict(
        source="routeB31_rb108_growth",
        notes=(
            "pp_rows are odd prime-power levels m=j+4 (where the constant "
            "section b_m^L is nontrivial). g_upper=L comes from the kernel "
            "word Y_j^L, shorter than RB108's split word in general."
        ),
        arithmetic_table_j2_61=arith,
        nontrivial_prime_power_rows=pp_rows,
        direct_small_levels=small,
        j7_orbit_check=orbit7,
        local_commutator_table=local_table,
        template_product_bounds=templ,
        trigger_comparison=triggers,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB31_rb108_growth.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "small_levels": [
            {k: r[k] for k in (
                "j", "L", "pair_count", "nontrivial_kernel_count",
                "distinct_element_count", "alpha_commuting_count",
                "word_length", "base_M", "Y_j_power_L_nontrivial",
            )} for r in small
        ],
        "j7_orbit": orbit7,
        "num_nontrivial_levels_j2_61": len(pp_rows),
        "first_nontrivial_levels": [
            {k: r[k] for k in (
                "j", "m", "L", "split_word_length", "base_M",
                "full_kernel_shorter_than_M", "alpha_shorter_than_M",
            )} for r in pp_rows[:10]
        ],
        "template_bounds": [
            {k: v for k, v in row.items() if k != "active_levels"}
            for row in templ
        ],
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
