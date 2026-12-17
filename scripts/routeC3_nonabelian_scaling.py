#!/usr/bin/env python3
"""Route C3 diagnostics: scaling of nonabelian terms and kernel-layer mass.

Reads the atlas SQLite database and selected atlas JSON censuses (read-only),
summarizes how cycle-type / exact-class counts scale with radius R, compares
global nonabelian/derived layer growth in level n, and computes the exact
lamplighter finite quotients Q_n for n=6,8,10: derived subgroup, action image
factor o_N, ball intersection with the derived subgroup, and (for n=6,8)
exact conjugacy classes met by the ball.

Writes only output/routeC3_nonabelian_scaling.json.
"""

import json
import math
import os
import sqlite3
from collections import deque
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC3_nonabelian_scaling.json")


def fit_line(xs, ys):
    n = len(xs)
    if n < 2:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0:
        return None
    a = sxy / sxx
    b = my - a * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a * x + b)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
    return {"slope": a, "intercept": b, "r2": r2}


def summarize_count_rows(rows, count_key):
    """rows: list dicts with R and count_key (positive counts)."""
    pts = [(int(r["R"]), int(r[count_key])) for r in rows
           if r.get(count_key) is not None and int(r["R"]) >= 1
           and int(r[count_key]) > 0]
    if len(pts) < 2:
        return None
    pts.sort()
    Rs = [p[0] for p in pts]
    Cs = [p[1] for p in pts]
    logC = [math.log(c) for c in Cs]
    lin_R = fit_line(Rs, logC)
    lin_sqrt = fit_line([math.sqrt(r) for r in Rs], logC)
    rates = [math.log(c) / r for r, c in pts]
    # local log multiplier between final two distinct radii
    local_slope = None
    if Rs[-1] > Rs[-2]:
        local_slope = (logC[-1] - logC[-2]) / (Rs[-1] - Rs[-2])
    return {
        "R_min": Rs[0],
        "R_max": Rs[-1],
        "count_at_Rmax": Cs[-1],
        "log_count_over_R_at_Rmax": rates[-1],
        "rate_sequence": [
            {"R": r, "count": c, "log_over_R": math.log(c) / r}
            for r, c in pts
        ],
        "fit_logC_vs_R": lin_R,
        "fit_logC_vs_sqrtR": lin_sqrt,
        "local_log_slope_last": local_slope,
    }


# ---------------------------------------------------------------------------
# Lamplighter finite quotients (wreath recursion a = sigma(b,a), b = (b,a)).
# ---------------------------------------------------------------------------

def perm_compose(p, q):
    """p o q, permutations represented as image tuples."""
    return tuple(p[q[i]] for i in range(len(q)))


def perm_inv(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


def perm_comm(y, x):
    return perm_compose(perm_compose(y, x),
                        perm_compose(perm_inv(y), perm_inv(x)))


def perm_lift(sigma, s0, s1):
    """Binary rooted-tree lift: sigma is a 2-tuple (sigma(0),sigma(1))."""
    m = len(s0)
    n = 2 * m
    p = [0] * n
    for b in (0, 1):
        sb = s0 if b == 0 else s1
        nb = sigma[b]
        for r in range(m):
            p[b * m + r] = nb * m + sb[r]
    return tuple(p)


def lamplighter_generators(n):
    if n == 0:
        return (0,), (0,)
    a0, b0 = lamplighter_generators(n - 1)
    # a = sigma(b,a), b = (b,a)
    return perm_lift((1, 0), b0, a0), perm_lift((0, 1), b0, a0)


def subgroup_closure(gens):
    if not gens:
        return {()}
    e = tuple(range(len(gens[0])))
    seen = {e}
    q = deque([e])
    allg = list(gens) + [perm_inv(g) for g in gens]
    while q:
        x = q.popleft()
        for g in allg:
            y = perm_compose(g, x)
            if y not in seen:
                seen.add(y)
                q.append(y)
    return seen


def subgroup_from_basis(basis):
    e = tuple(range(len(basis[0]))) if basis else ()
    S = {e}
    for x in basis:
        S |= {perm_compose(x, y) for y in list(S)}
    return S


def matrix_from_perm_on_basis(g, basis, elem_to_mask):
    """Matrix of n -> g n g^-1 on N~F2^r, as tuple of column masks."""
    gi = perm_inv(g)
    cols = []
    for x in basis:
        y = perm_compose(perm_compose(g, x), gi)
        cols.append(elem_to_mask[y])
    return tuple(cols)


def apply_matrix(cols, mask):
    out = 0
    while mask:
        b = (mask & -mask).bit_length() - 1
        out ^= cols[b]
        mask &= mask - 1
    return out


def mat_compose(A, B):
    """A o B on column vectors over F2."""
    return tuple(apply_matrix(A, col) for col in B)


def linear_group_size(gen_mats):
    ident = tuple(1 << i for i in range(len(gen_mats[0])))
    seen = {ident}
    q = deque([ident])
    while q:
        cur = q.popleft()
        for m in gen_mats:
            for z in (mat_compose(m, cur), mat_compose(cur, m)):
                if z not in seen:
                    seen.add(z)
                    q.append(z)
    return len(seen)


def lamplighter_diagnostics(n, rmax=10, exact_classes=False):
    a, b = lamplighter_generators(n)
    ai, bi = perm_inv(a), perm_inv(b)
    e = tuple(range(len(a)))
    gens = [a, b, ai, bi]

    # Derived subgroup N = [Q,Q], elementary abelian in this quotient.
    # Conjugates c_k = a^k c a^-k of c=[a,b] give a basis.
    c = perm_comm(a, b)
    basis = []
    x = c
    while True:
        S = subgroup_from_basis(basis)
        if x in S:
            break
        basis.append(x)
        x = perm_compose(perm_compose(a, x), ai)
        if len(basis) > n + 5:
            break
    N = subgroup_from_basis(basis)
    elem_to_mask = {}
    for mask in range(1 << len(basis)):
        y = e
        for j, bj in enumerate(basis):
            if (mask >> j) & 1:
                y = perm_compose(bj, y)
        elem_to_mask[y] = mask

    # Action image o_N = |Q : N C_Q(N)| generated by conjugations by a,b.
    mats = [matrix_from_perm_on_basis(g, basis, elem_to_mask)
            for g in (a, b, ai, bi)]
    o_N = linear_group_size(mats)

    # Ball up to rmax, and intersection with N.
    ball = {e}
    frontier = [e]
    ball_rows = []
    for R in range(1, rmax + 1):
        nxt = []
        for y in frontier:
            for g in gens:
                z = perm_compose(g, y)
                if z not in ball:
                    ball.add(z)
                    nxt.append(z)
        frontier = nxt
        ball_rows.append({
            "R": R,
            "ball": len(ball),
            "ball_in_N": len(ball & N),
            "bound_ballN_over_oN": math.ceil(len(ball & N) / o_N),
            "analytic_lamp_lb": (
                1 << (max(0, (R - 4) // 6) + 1) if R >= 4 else 1
            ),
        })
        if not nxt:
            break

    out = {
        "n": n,
        "degree": len(a),
        "N_size": len(N),
        "N_rank": len(basis),
        "N_elementary_abelian_verified": len(N) == (1 << len(basis)),
        "o_N_action_image": o_N,
        "ball_rows": ball_rows,
    }

    if exact_classes and len(ball) <= 5000:
        # Compute all Q-conjugacy classes and those met by each ball radius.
        G = subgroup_closure([a, b])
        unassigned = set(G)
        cls = {}
        cid = 0
        while unassigned:
            x0 = next(iter(unassigned))
            q = deque([x0])
            orb = {x0}
            unassigned.discard(x0)
            while q:
                y = q.popleft()
                for g in (a, b):
                    gi = perm_inv(g)
                    z = perm_compose(perm_compose(g, y), gi)
                    if z not in orb:
                        orb.add(z)
                        unassigned.discard(z)
                        q.append(z)
            for z in orb:
                cls[z] = cid
            cid += 1
        out["group_order"] = len(G)
        out["global_classes"] = cid
        ball2 = {e}
        front2 = [e]
        exact_rows = []
        for R in range(1, rmax + 1):
            nxt = []
            for y in front2:
                for g in gens:
                    z = perm_compose(g, y)
                    if z not in ball2:
                        ball2.add(z)
                        nxt.append(z)
            front2 = nxt
            exact_rows.append({
                "R": R,
                "ball": len(ball2),
                "exact_classes_met": len({cls[z] for z in ball2}),
                "classes_in_N_met": len({cls[z] for z in ball2 & N}),
            })
            if not nxt:
                break
        out["exact_rows"] = exact_rows
    return out


def parse_abelian_order(s):
    if not s or s in ("-", "1"):
        return 1 if s == "1" else None
    try:
        v = 1
        for part in s.split(","):
            part = part.strip()
            if part:
                v *= int(part)
        return v
    except Exception:
        return None


def main():
    result = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "source": "routeC3_nonabelian_scaling",
        "atlas_ball_scaling": [],
        "alternating_tower_diagonals": [],
        "level_layer_invariants": {},
        "lamplighter_quotients": [],
    }

    con = sqlite3.connect(DB)
    cur = con.cursor()

    # Curated named/structured ball census rows.
    wanted_sources = [
        "named_basilica", "named_basilica_deep",
        "named_gs3", "named_gs3_l6",
        "named_hanoi", "named_hanoi3_deep",
        "named_bellaterra_m8", "bellaterra_L4_exact",
        "named_a2t454_L4_exact", "stage4_a2t_L5",
        "stage4_a3t", "named_fg_l7_deep",
        "named_hanoi3_l7_deep",
    ]
    for src, model, R, ball, inv, cnt, note in cur.execute(
            "select source,model,R,ball,invariant,count,note "
            "from ball_census order by source,model,R"):
        if src not in wanted_sources:
            continue
        row = {"R": R, "ball": ball, "count": cnt,
               "invariant": inv}
        key = (src, model, inv)
        found = None
        for item in result["atlas_ball_scaling"]:
            if (item["source"], item["model"], item["invariant"]) == key:
                found = item
                break
        if found is None:
            found = {"source": src, "model": model, "invariant": inv,
                     "rows": []}
            result["atlas_ball_scaling"].append(found)
        found["rows"].append(row)

    for item in result["atlas_ball_scaling"]:
        item["summary"] = summarize_count_rows(item["rows"], "count")

    # Additional standalone JSON censuses.
    extra_json = [
        ("results/atlas/automata_ball_3_2_773_m8.json", "types", "bellaterra_m8_json"),
        ("results/atlas/grigorchuk_five_ball_classes.json", "types", "grigorchuk_five"),
    ]
    for rel, key, label in extra_json:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        d = json.load(open(path))
        rows = d.get("rows", [])
        result["atlas_ball_scaling"].append({
            "source": label,
            "model": d.get("model", d.get("generators", label)),
            "invariant": key,
            "rows": rows,
            "summary": summarize_count_rows(rows, key),
        })

    # Alternating tower diagonals (growing degrees; not finite-state).
    for D in range(2, 7):
        path = os.path.join(ROOT, "results", "atlas",
                            f"alt_growing_exact_classes_d{D}.json")
        if not os.path.exists(path):
            continue
        d = json.load(open(path))
        rows = d.get("rows", [])
        result["alternating_tower_diagonals"].append({
            "depth": D,
            "model": d.get("model"),
            "dims": d.get("dims"),
            "log_order": d.get("log_order"),
            "log_k": d.get("log_k"),
            "exact_summary": summarize_count_rows(rows, "exact_invariants"),
            "cycle_summary": summarize_count_rows(rows, "cycle_types"),
            "rows": rows,
        })

    # Level-layer invariants for selected named families.
    selected = ["grig012", "basilica", "gs3", "hanoi3",
                "a2t_ef03468c01", "a2t_79bbe62a34"]
    for name in selected:
        row = cur.execute(
            "select id from presentation where name=?", (name,)).fetchone()
        if row is None:
            continue
        pid = row[0]
        lv = []
        prev_order = None
        for n, order_text, order_bits, classes, ab, ab_order, d2, center in cur.execute(
                "select n,order_text,order_bits,classes,abelian,abelian_order,"
                "derived2,center from level where presentation_id=? order by n",
                (pid,)):
            try:
                ord_int = int(order_text)
                order_log2 = math.log2(ord_int)
            except Exception:
                order_log2 = None
            ab_int = parse_abelian_order(ab_order) if ab != "-" else None
            ab_log2 = math.log2(ab_int) if ab_int else None
            derived_log2 = (order_log2 - ab_log2
                            if order_log2 is not None and ab_log2 is not None
                            else None)
            kernel_log2 = (order_log2 - prev_order
                           if order_log2 is not None and prev_order is not None
                           else None)
            lv.append({
                "n": n,
                "order_log2": order_log2,
                "order_bits_recorded": order_bits,
                "abelian_order_log2": ab_log2,
                "derived_subgroup_log2": derived_log2,
                "kernel_of_previous_level_log2": kernel_log2,
                "classes": classes if classes and classes > 0 else None,
                "class_log": math.log(classes) if classes and classes > 0 else None,
                "derived2_size": d2,
            })
            if order_log2 is not None:
                prev_order = order_log2
        result["level_layer_invariants"][name] = lv

    # Lamplighter exact diagnostics.
    result["lamplighter_quotients"].append(
        lamplighter_diagnostics(6, rmax=10, exact_classes=True))
    result["lamplighter_quotients"].append(
        lamplighter_diagnostics(8, rmax=10, exact_classes=True))
    result["lamplighter_quotients"].append(
        lamplighter_diagnostics(10, rmax=10, exact_classes=False))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
