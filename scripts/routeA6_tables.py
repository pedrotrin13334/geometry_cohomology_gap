#!/usr/bin/env python3
"""Route A6 finite-group type/derived-length tables.

Pure-Python exact computations supporting docs/agent_routeA6_report.md:
  * divisor-bounded E_S(T) (RA7) versus Omega-refined exponent set
    Omega_S(T) = {m S-smooth : Omega(m) <= T-1};
  * exact T_* thresholds from the classical restricted-Burnside orders
    R(1,m)=C_m, R(r,2)=C_2^r, R(r,3) (Levi--van der Waerden);
  * RA21 versus Frattini order lower bounds for p-groups at T=2;
  * metabelian explicit order bound log2 table.

No shared docs are modified.  Output: output/routeA6_tables.json.
"""

import json
import math
from itertools import product

PRIMES_SMALL = [2, 3, 5, 7]


def factorize(n):
    fac = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac


def omega(n):
    return sum(factorize(n).values())


def tau_div(n):
    out = 1
    for e in factorize(n).values():
        out *= e + 1
    return out


def enumerate_smooth(S, max_omega):
    """All S-smooth m with Omega(m) <= max_omega, as list of ints."""
    S = sorted(S)
    out = []
    ranges = [range(0, max_omega + 1) for _ in S]
    for exps in product(*ranges):
        if sum(exps) <= max_omega:
            m = 1
            for p, e in zip(S, exps):
                m *= p ** e
            out.append(m)
    return sorted(set(out))


def E_S_table(S, Tmax):
    rows = []
    for T in range(1, Tmax + 1):
        # S-smooth n with tau(n) <= T: exponent e_p satisfies e_p+1 <= T.
        valid = []
        ranges = [range(0, T) for _ in S]
        for exps in product(*ranges):
            td = 1
            for e in exps:
                td *= e + 1
            if td <= T:
                m = 1
                for p, e in zip(S, exps):
                    m *= p ** e
                valid.append(m)
        lcm_val = 1
        for m in valid:
            lcm_val = math.lcm(lcm_val, m)
        m_max = max(valid)
        omega_set = enumerate_smooth(S, T - 1)
        rows.append(
            {
                "T": T,
                "N_S_count": len(valid),
                "M_S": m_max,
                "E_S": lcm_val,
                "E_S_omega": omega(lcm_val),
                "Omega_set": omega_set,
                "Omega_set_count": len(omega_set),
                "Omega_max_m": max(omega_set),
                "Omega_max_omega": max(omega(m) for m in omega_set),
            }
        )
    return rows


def known_R_order(r, m):
    """Exact |R(r,m)| for the small exponents used here; None otherwise."""
    if m == 1:
        return 1
    if r == 1:
        # R(1,m) = C_m.
        return m
    if m == 2:
        # Exponent 2 finite groups are elementary abelian.
        return 2 ** r
    if m == 3:
        # Free Burnside group exponent 3 (Levi--van der Waerden):
        # order 3^{r + C(r,2) + C(r,3)}.
        c2 = r * (r - 1) // 2
        c3 = r * (r - 1) * (r - 2) // 6 if r >= 3 else 0
        return 3 ** (r + c2 + c3)
    return None


def Omega_order_threshold(r, S, dmax):
    """Compute T_* for d=1..dmax from M_{r,S}(T)=max_{Omega(m)<=T-1}|R(r,m)|.

    Returns entries with T_exact when the first T whose known M reaches
    2^d is determined and no earlier T is unknown; otherwise lower_bound.
    """
    rows = []
    for d in range(1, dmax + 1):
        target = 2 ** d
        decided = None
        for T in range(1, 12):
            omega_set = enumerate_smooth(S, T - 1)
            vals = [known_R_order(r, m) for m in omega_set]
            if all(v is not None for v in vals):
                M = max(vals)
                if M >= target:
                    decided = {"d": d, "T_star_order_Omega": T, "T_scope": "exact"}
                    break
            else:
                # Cannot certify T; earlier certified T values were < target.
                decided = {
                    "d": d,
                    "T_star_order_Omega": T,
                    "T_scope": "at_least",
                    "unknown_exponents": [m for m, v in zip(omega_set, vals) if v is None],
                }
                break
        rows.append(decided)
    return rows


def RA7_E_threshold_r1(S, dmax):
    """r=1: R(1,m)=m, so the old E_S(T) bound is exactly E_S(T)>=2^d."""
    rows = []
    for T in range(1, 12):
        pass
    for d in range(1, dmax + 1):
        target = 2 ** d
        for T in range(1, 12):
            e = max(row["E_S"] for row in E_S_table(S, T) if row["T"] == T)
            if e >= target:
                rows.append({"d": d, "T_star_RA7_E": T})
                break
    return rows


def p_group_T2_thresholds():
    """Compare order-bound depth allowances at T=2 for p=2,3.

    A p-group with T<=2 has exp <= p (since at most 2 element orders:
    1 and p; exponent p).  |R(r,p)| is known for p=2,3.  Order bounds:
      RA10/A4: |P| >= 2^d = p^{d log_p 2} -> d <= floor(log2 |R|).
      RA21:    |P| >= p^{2^{d-1}} -> 2^{d-1} <= L, L=log_p |R|.
      A4-2:    |P| >= p^{2d-1} -> 2d-1 <= L.
      combined max(2^{d-1}, 2d-1) <= L.
    """
    rows = []
    for p in (2, 3):
        for r in range(1, 9):
            order = known_R_order(r, p)
            L = int(round(math.log(order, p)))
            assert p ** L == order

            def max_d(pred):
                best = 0
                for d in range(1, 20):
                    if pred(d):
                        best = d
                    else:
                        break
                return best

            d_order = max_d(lambda d: 2 ** d <= order)
            d_ra21 = max_d(lambda d: 2 ** (d - 1) <= L)
            d_frattini = max_d(lambda d: 2 * d - 1 <= L)
            d_comb = max_d(lambda d: max(2 ** (d - 1), 2 * d - 1) <= L)
            rows.append(
                {
                    "p": p,
                    "r": r,
                    "log_p_R(r,p)": L,
                    "log2_R": round(math.log2(order), 4),
                    "max_d_order_2d": d_order,
                    "max_d_RA21": d_ra21,
                    "max_d_Frattini_A4": d_frattini,
                    "max_d_combined": d_comb,
                }
            )
    return rows


def metabelian_log2_bounds():
    rows = []
    for r in (2, 3, 4):
        for m in (2, 3, 4, 6, 8, 12, 24, 72):
            expo = r + (r * (r - 1) // 2) * (m ** r)
            rows.append(
                {
                    "r": r,
                    "m": m,
                    "log2_order_bound": expo * math.log2(m),
                    "exponent_of_m_in_bound": expo,
                }
            )
    return rows


def main():
    out = {
        "definitions": {
            "E_S(T)": "lcm of S-smooth n with tau(n)<=T (RA7 divisor-bounded)",
            "Omega_S(T)": "S-smooth m with Omega(m)<=T-1 (single-group exponent bound)",
            "Omega(m)": "total number of prime factors with multiplicity",
            "R(r,m)": "largest finite r-generated group of exponent dividing m",
        },
        "E_vs_Omega_tables": {},
        "T_star_Omega_order": {},
        "T_star_RA7_E_r1": {},
        "p_group_T2": p_group_T2_thresholds(),
        "metabelian_order_bounds": metabelian_log2_bounds(),
    }

    for S in ([2], [3], [2, 3], [2, 3, 5]):
        key = "{" + ",".join(map(str, S)) + "}"
        out["E_vs_Omega_tables"][key] = E_S_table(S, 8)
        out["T_star_RA7_E_r1"][key] = RA7_E_threshold_r1(S, 25)

    for S in ([2], [3], [2, 3]):
        key = "{" + ",".join(map(str, S)) + "}"
        out["T_star_Omega_order"][key] = {}
        for r in (1, 2, 3, 4):
            out["T_star_Omega_order"][key][f"r={r}"] = Omega_order_threshold(r, S, 25)

    with open("output/routeA6_tables.json", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("wrote output/routeA6_tables.json")


if __name__ == "__main__":
    main()
