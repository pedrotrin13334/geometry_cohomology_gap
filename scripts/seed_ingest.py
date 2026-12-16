#!/usr/bin/env python3
"""Seed ingestion, profiling, certificates, screening, and cloud update.

Input: JSON batch of explicit automata seeds (default
data/seed_batch_initial.json; or paths given as CLI arguments).  Supported
kinds:
  * kind="mealy": explicit finite-state Mealy automaton (states,
    alphabet, transitions, outputs/root permutations, sections are states).
    GAP computes level quotients level 1..horizon (order, classes, derived2,
    center, abelian invariants, simple/solvable flags, normal-maximal or
    simple-composition chain with factor lengths).  A level above the chain
    order cap but of prime-power order is handled by the exact p-group
    theorem; others are recorded ORDER_BOUND/TIMEOUT, never silently dropped.
  * kind="finite_group": finite permutation group as trivial-section
    automaton (degree, generators).  The level quotient is isomorphic to the
    group at every level; GAP computes order/classes/structure/chain.
Optional ball census (level m, radius R, cap) computes beta, gamma_max,
margin, h_type for candidate feasibility screening.

Profiles use the v2 definitions (minimal reduced Mealy state count k1_v2;
factor description length l(C_p)=log2 p for cyclic prime factors and l(Q)=d(Q)
for non-cyclic simple factors; theta=0,1/2,1).

Outputs:
  data/seed_registry.json                         cumulative seed registry
  output/seed_registry_v2.{csv,json}              flat seed table
  output/seed_registry_detail.json                full per-seed profiles/levels
  output/seed_cloud_v2.{csv,json}                 atlas+pilots+directions+seeds
  output/seed_cloud_region_boxes_v2.{csv,json}
  output/seed_cloud_region_separation_v2.{csv,json}
  output/seed_cloud_fibers_v2.{csv,json}
  output/seed_cloud_projection_residuals_v2.{csv,json}
  data/seed_cloud_summary_v2.json
  output/seed_validation_report.json
"""
import csv
import json
import math
import os
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from minimal_states import minimize_table, parse_cycle_perm

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
SCRIPT_VERSION = "seed-ingestion-v1.0"
DEFAULT_BATCH = os.path.join(DATA, "seed_batch_initial.json")
GAP_RAW = os.path.join(DATA, "seed_profile_raw.tsv")
GAP_SCRIPT = os.path.join(DATA, "generated_seed_profile.g")
DEFAULTS = {
    "horizon": 4,
    "class_cap": 200000,
    "chain_order_cap": 5000,
    "max_points": 20000,
}


def log2_int(n):
    try:
        return math.log2(n)
    except OverflowError:
        return (n.bit_length() - 1) * math.log(2.0) + math.log2(n / float(1 << (n.bit_length() - 1)))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def factorint(n):
    fac = {}
    x = n
    d = 2
    while d * d <= x and d <= 100000:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x //= d
                e += 1
            fac[d] = e
        d = 3 if d == 2 else d + 2
    if x > 1:
        fac[x] = fac.get(x, 0) + 1
    return fac


def slope(xs, ys):
    if len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else None


def log_int(x):
    if x is None or x <= 0:
        return 0.0
    try:
        return math.log(x)
    except OverflowError:
        return (x.bit_length() - 1) * math.log(2)


def abelian_order(ab):
    if not ab or ab == "-":
        return 1
    p = 1
    for part in str(ab).split(","):
        part = part.strip()
        if part:
            try:
                p *= int(part)
            except ValueError:
                return 1
    return p


def gap_list_ints(lst):
    return ",".join(str(x) for x in lst)


def build_gap_script(specs, raw_path):
    lines = [
        'LoadPackage("fr");;',
        'LoadPackage("geometry_cohomology_gap");;',
        'out := OutputTextFile("%s", false);;' % raw_path,
        'J := function(l) return JoinStringsWithSeparator(List(l, String), ","); end;;',
        r'''
BuildChain := function(G)
  local cur, ms, nms, pick, idx, d, factors, dvec, allnormal, method, q;
  cur := G; factors := []; dvec := []; allnormal := true;
  while Size(cur) > 1 do
    ms := MaximalSubgroups(cur);
    nms := Filtered(ms, m -> IsNormal(cur, m));
    if Length(nms) > 0 then
      pick := nms[1];
      idx := Index(cur, pick);
      if IsPrimeInt(idx) then d := 1; else q := FactorGroup(cur, pick); d := Length(MinimalGeneratingSet(q)); fi;
      Add(factors, idx); Add(dvec, d);
      cur := pick;
    else
      idx := Size(cur);
      d := Length(MinimalGeneratingSet(cur));
      Add(factors, idx); Add(dvec, d);
      allnormal := false;
      cur := TrivialSubgroup(cur);
    fi;
  od;
  if allnormal then method := "normal_maximal"; else method := "normal_maximal_plus_simple_composition_fallback"; fi;
  return rec(factors:=factors, factor_d:=dvec, method:=method);
end;;
DoLine := function(name, n, G, class_cap, chain_cap)
  local ord, cl, ab, d2, cen, simple, solv, ming, ch, facs, dvec, method, status;
  ord := Size(G);
  if ord <= class_cap then
    cl := Length(ConjugacyClasses(G));
    ab := J(AbelianInvariants(G));
    d2 := Size(DerivedSubgroup(DerivedSubgroup(G)));
    cen := Size(Center(G));
  else
    cl := 0; ab := "-"; d2 := 0; cen := 0;
  fi;
  if ord <= chain_cap then
    simple := IsSimpleGroup(G);
    solv := IsSolvableGroup(G);
    ch := BuildChain(G);
    facs := J(ch.factors);
    dvec := J(ch.factor_d);
    method := ch.method;
    status := "OK";
    ming := Length(MinimalGeneratingSet(G));
  else
    simple := false; solv := false;
    facs := ""; dvec := ""; method := "CHAIN_ORDER_BOUND"; status := "ORDER_BOUND"; ming := 0;
  fi;
  WriteAll(out, Concatenation("SEEDLINE\t", name, "\t", String(n), "\t",
    String(ord), "\t", String(cl), "\t", String(d2), "\t", ab, "\t",
    String(cen), "\t", String(simple), "\t", String(solv), "\t",
    String(ming), "\t", facs, "\t", dvec, "\t", method, "\t", status, "\n"));
end;;
''',
    ]
    for idx, s in enumerate(specs):
        name = s["name"]
        horizon = int(s.get("horizon", DEFAULTS["horizon"]))
        class_cap = int(s.get("class_cap", DEFAULTS["class_cap"]))
        chain_cap = int(s.get("chain_order_cap", DEFAULTS["chain_order_cap"]))
        max_points = int(s.get("max_points", DEFAULTS["max_points"]))
        if s["kind"] == "mealy":
            tr = s["transitions"]
            ou = s["outputs"]
            d = int(s["alphabet"])
            dtxt = "[" + ",".join("[" + ",".join(str(x) for x in row) + "]" for row in tr) + "]"
            otxt = "[" + ",".join(str(o) for o in ou) + "]"
            lines.append('tr := %s;; ou := %s;;' % (dtxt, otxt))
            lines.append('for n in [1..%d] do' % horizon)
            lines.append('  if %d^n <= %d then' % (d, max_points))
            lines.append('    gens := List([1..%d], s -> ActivityPerm(MealyElement(tr, ou, s), n));;' % len(tr))
            lines.append('    DoLine("%s", n, Group(gens), %d, %d);' % (name, class_cap, chain_cap))
            lines.append('  else')
            lines.append('    WriteAll(out, Concatenation("SEEDLINE\\t", "%s", "\\t", String(n), "\\tBOUND\\t0\\t0\\t-\\t0\\tfalse\\tfalse\\t0\\t\\t\\tPOINT_BOUND\\tPOINT_BOUND\\n"));' % name)
            lines.append('  fi;')
            lines.append('od;')
        elif s["kind"] == "finite_group":
            gtxt = "[" + ",".join(str(g) for g in s["generators"]) + "]"
            lines.append('G := Group(%s);;' % gtxt)
            lines.append('DoLine("%s", 1, G, %d, %d);' % (name, class_cap, chain_cap))
        else:
            raise ValueError("unknown seed kind %r" % s["kind"])
    lines.append('CloseStream(out);')
    lines.append('QUIT;')
    with open(GAP_SCRIPT, "w") as fh:
        fh.write("\n".join(lines))


def run_gap_profile(specs):
    build_gap_script(specs, GAP_RAW)
    try:
        proc = subprocess.run(["gap", "-q", "-b", GAP_SCRIPT], capture_output=True, text=True, timeout=300)
        exit_code = proc.returncode
        err_tail = proc.stderr[-2000:]
        timed_out = False
    except subprocess.TimeoutExpired as e:
        exit_code = -1
        err_tail = "GAP TIMEOUT 300s"
        timed_out = True
    rows = defaultdict(list)
    if os.path.exists(GAP_RAW):
        with open(GAP_RAW) as fh:
            for line in fh:
                if not line.startswith("SEEDLINE\t"):
                    continue
                p = line.rstrip("\n").split("\t")
                if len(p) < 15:
                    continue
                name = p[1]
                n = int(p[2])
                status = p[14]
                if p[3] == "BOUND":
                    rows[name].append({
                        "n": n, "order": None, "classes": 0, "derived2": 0,
                        "abelian": "-", "center": 0, "simple": False, "solvable": False,
                        "mingens": 0, "factors": [], "factor_d": [], "chain_method": "POINT_BOUND",
                        "status": status,
                    })
                    continue
                factors = [int(x) for x in p[11].split(",") if x.strip()]
                fd = [int(x) for x in p[12].split(",") if x.strip()]
                rows[name].append({
                    "n": n, "order": int(p[3]), "classes": int(p[4]),
                    "derived2": int(p[5]), "abelian": p[6], "center": int(p[7]),
                    "simple": p[8].strip() == "true", "solvable": p[9].strip() == "true",
                    "mingens": int(p[10]), "factors": factors, "factor_d": fd,
                    "chain_method": p[13], "status": status,
                })
    return rows, {"gap_exit": exit_code, "gap_timed_out": timed_out, "gap_stderr_tail": err_tail}


def compute_level_k2s(row):
    """Return profile dict for one level row or None."""
    n = row["order"]
    if n is None or n <= 1:
        return None
    factors = row.get("factors") or []
    fd = row.get("factor_d") or []
    method = row.get("chain_method", "")
    if row["status"] == "OK" and factors:
        lengths = []
        for fo, d in zip(factors, fd):
            if is_prime(fo):
                lengths.append(math.log2(fo))
            else:
                if d <= 0:
                    return None
                lengths.append(float(d))
        method = row["chain_method"]
    else:
        fac = factorint(n)
        if len(fac) == 1:
            p, e = next(iter(fac.items()))
            factors = [p] * e
            lengths = [math.log2(p)] * e
            method = "p_group_theorem (GAP chain bound)"
        else:
            return None
    lg = log2_int(n)
    if lg <= 0:
        return None
    sums = []
    for theta in (0.0, 0.5, 1.0):
        s = sum((1.0 - theta) + theta * L for L in lengths)
        sums.append(s / lg)
    return {
        "n": row["n"], "order": n, "factors": factors, "factor_lengths": lengths,
        "method": method,
        "k2_v2_theta0": sums[0], "k2_v2_theta05": sums[1], "k2_v2_theta1": sums[2],
    }


def compute_screening(rows, finite_by_construction=False, horizon=4):
    """Prior-atlas growth prefilter metrics on the seed's level sequence."""
    ok = sorted([r for r in rows if r.get("order") is not None and r["classes"] > 0],
                key=lambda r: r["n"])
    res = {
        "class_rate": None, "class_rate_prev": None, "order_rate": None,
        "abelian_rate": None, "alpha": None, "alpha_g": None,
        "alpha_trend": None, "orbit_ratio": None, "metabelian": None,
        "finite": None, "heuristic_label": "insufficient",
        "excluded_reason": "insufficient", "may_be_subexponential": 0,
        "class_regime": "insufficient", "n_class_levels": len(ok),
    }
    if finite_by_construction:
        res.update({"finite": True, "metabelian": None, "heuristic_label": "finite",
                    "excluded_reason": "finite", "may_be_subexponential": 0,
                    "class_regime": "finite"})
        if not ok:
            return res
    if len(ok) < 2:
        return res
    ns = [r["n"] for r in ok]
    orders = [r["order"] for r in ok]
    ks = [r["classes"] for r in ok]
    abors = [abelian_order(r["abelian"]) for r in ok]
    ders = [orders[i] // abors[i] if abors[i] > 0 else 1 for i in range(len(ok))]
    lk = [log_int(k) for k in ks]
    lo = [log_int(o) for o in orders]
    la = [log_int(a) for a in abors]
    ld = [log_int(d) for d in ders]
    nlev = len(ns)
    w = min(4, nlev)
    first = nlev - w
    order_rate = slope(ns[first:], lo[first:])
    abelian_rate = slope(ns[first:], la[first:])
    class_rate = slope(ns[first:], lk[first:])
    prev = slope(ns[:first + 1], lk[:first + 1]) if first >= 2 else None
    alpha = lk[-1] / ld[-1] if (ders[-1] > 1 and ks[-1] > 1) else None
    alpha_trend = None
    if alpha is not None and first >= 0 and ders[first] > 1 and ks[first] > 1:
        alpha_trend = alpha - lk[first] / ld[first]
    orbit_ratio = None
    if orders[-1] > 0 and abors[-1] > 0:
        lr = lk[-1] + 2 * la[-1] - lo[-1]
        orbit_ratio = math.exp(min(lr, 700)) if lr < 700 else float("inf")
    metabelian = all(r["derived2"] == 1 for r in ok)
    finite = finite_by_construction or (
        nlev >= 2 and orders[-1] == orders[-2] and ks[-1] == ks[-2])
    excluded = 0
    reason = None
    label = "candidate"
    if finite:
        excluded, reason, label = 1, "finite", "finite"
    elif metabelian and order_rate is not None and order_rate > 0.02 \
            and (abelian_rate is None or order_rate - abelian_rate > 0.02):
        excluded, reason, label = 1, "orbit_bound", "exponential"
    elif class_rate is not None and class_rate > 0.02 \
            and (prev is None or class_rate >= 0.8 * prev):
        excluded, reason, label = 1, "heuristic_rate", "exponential"
    may = 0 if excluded else 1
    if may:
        label = "slow_or_decaying"
    alpha_g = lk[-1] / lo[-1] if (lo[-1] > 0 and lk[-1] > 0) else None
    if finite:
        regime = "finite"
    elif may:
        regime = "class_poor_candidate"
    elif label == "exponential":
        regime = "class_rich"
    else:
        regime = "insufficient"
    res.update({
        "class_rate": class_rate, "class_rate_prev": prev, "order_rate": order_rate,
        "abelian_rate": abelian_rate, "alpha": alpha, "alpha_g": alpha_g,
        "alpha_trend": alpha_trend, "orbit_ratio": orbit_ratio,
        "metabelian": metabelian, "finite": finite, "heuristic_label": label,
        "excluded_reason": reason or label, "may_be_subexponential": may,
        "class_regime": regime,
    })
    return res


def level_perms_mealy(root_imgs, trans, m, states, d):
    """root_imgs[s] = tuple image (1-based -> 0-based list); trans 1-based -> use 0-based list."""
    if m == 0:
        return [[0] for _ in range(states)]
    prev = level_perms_mealy(root_imgs, trans, m - 1, states, d)
    half = d ** (m - 1)
    out = []
    for s in range(states):
        p = [0] * (d * half)
        for x in range(d):
            img = root_imgs[s][x]  # 0-based
            sec = prev[trans[s][x] - 1]
            base = x * half
            ibase = img * half
            for v in range(half):
                p[base + v] = ibase + sec[v]
        out.append(p)
    return out


def cycle_type_perm(p, n):
    seen = [False] * n
    lengths = []
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lengths.append(l)
    return tuple(sorted(lengths))


def ball_census_mealy(trans, outs, d, m, R, cap=20000):
    states = len(trans)
    root_imgs = [tuple(x - 1 for x in parse_cycle_perm(o, d)) for o in outs]
    perms = level_perms_mealy(root_imgs, trans, m, states, d)
    n = d ** m
    if n > 20000:
        return {"ball_level": m, "ball_R": R, "ball_capped": True,
                "status": "POINT_BOUND", "note": "d^m exceeds 20000"}
    gens = list(perms)
    for p in perms:
        inv = [0] * n
        for i, v in enumerate(p):
            inv[v] = i
        gens.append(inv)
    ident = tuple(range(n))
    ball = {ident}
    frontier = [ident]
    hist = {}
    capped = False
    reached = 0
    last_ratio = None
    prev_ball = 1
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = tuple(x[g[i]] for i in range(n))
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
                    t = cycle_type_perm(y, n)
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        last_ratio = len(ball) / prev_ball if prev_ball else None
        prev_ball = len(ball)
        reached = r
        if capped or not nxt:
            break
    beta = math.log(len(ball)) / R if len(ball) > 1 else 0.0
    types = len(hist) + (1 if hist else 0)
    max_f = max(hist.values()) if hist else 1
    mean_f = sum(hist.values()) / len(hist) if hist else 1.0
    gamma_max = math.log(max_f) / R if max_f > 1 else 0.0
    gamma_mean = math.log(mean_f) / R if mean_f > 1 else 0.0
    h_type = math.log(types) / R if types > 1 else 0.0
    return {
        "ball_level": m, "ball_R": R, "ball": len(ball), "types": types,
        "max_fiber": max_f, "mean_fiber": mean_f, "beta": beta,
        "gamma_max": gamma_max, "gamma_mean": gamma_mean,
        "margin": beta - gamma_max, "h_type": h_type,
        "ball_last_ratio": last_ratio, "ball_capped": capped,
        "ball_reached": reached, "status": "OK",
    }


def process_seed(spec, gap_rows, batch_path, atlas_names, pilot_names, direction_names):
    name = spec["name"]
    rows = sorted(gap_rows.get(name, []), key=lambda r: r["n"])
    kind = spec["kind"]
    horizon = int(spec.get("horizon", DEFAULTS["horizon"]))
    notes = []
    # k1_v2
    if kind == "mealy":
        tr = spec["transitions"]
        ou = spec["outputs"]
        d = int(spec["alphabet"])
        if spec.get("states") is not None and int(spec["states"]) != len(tr):
            notes.append("WARNING states field != len(transitions)")
        mini = minimize_table(tr, ou, d)
        k1 = mini["nontrivial_states"]
        k1_method = "minimal reduced Mealy states (Python partition refinement; trivial identity class removed)"
        notes.append("minimization=" + json.dumps(mini))
    elif kind == "finite_group":
        gens = spec["generators"]
        k1 = len(gens)
        k1_method = "number of given trivial-section generator states"
        notes.append("finite_group generators=%d" % k1)
        # sanity: order at level 1 should be finite group
    else:
        raise ValueError("unknown kind")

    # level profile computation
    level_profiles = []
    numeric_levels = []
    for r in rows:
        if r["order"] is None:
            level_profiles.append({"n": r["n"], "order": None, "k2_v2_theta05": None,
                                   "status": r["status"]})
            continue
        k2 = compute_level_k2s(r)
        # composition-length data (four-axis v3): factors of the
        # normal-maximal/simple-composition chain, or p-group theorem
        comp_len = None; cyc_count = None; nonab_count = None; comp_method = None
        if r["order"] == 1:
            comp_len = 0; cyc_count = 0; nonab_count = 0; comp_method = "trivial"
        elif r["status"] == "OK" and r.get("factors"):
            factors = r["factors"]
            comp_len = len(factors)
            cyc_count = sum(1 for fo in factors if is_prime(fo))
            nonab_count = comp_len - cyc_count
            comp_method = r.get("chain_method", "normal_maximal_chain")
        else:
            fac = factorint(r["order"])
            if len(fac) == 1:
                p0, e0 = next(iter(fac.items()))
                comp_len = e0; cyc_count = e0; nonab_count = 0
                comp_method = "p_group_theorem (order factorization)"
            elif r.get("factors"):
                factors = r["factors"]
                comp_len = len(factors)
                cyc_count = sum(1 for fo in factors if is_prime(fo))
                nonab_count = comp_len - cyc_count
                comp_method = "chain_factors"
        rec = {
            "n": r["n"], "order": r["order"], "classes": r["classes"],
            "derived2": r["derived2"], "abelian": r["abelian"],
            "simple": r["simple"], "solvable": r["solvable"],
            "status": r["status"],
            "mingens": r.get("mingens") if (r.get("mingens") or 0) > 0 else None,
            "composition_length": comp_len,
            "cyclic_prime_factors": cyc_count,
            "nonabelian_simple_factors": nonab_count,
            "composition_method": comp_method,
            "k2_v2_theta0": k2["k2_v2_theta0"] if k2 else None,
            "k2_v2_theta05": k2["k2_v2_theta05"] if k2 else None,
            "k2_v2_theta1": k2["k2_v2_theta1"] if k2 else None,
            "factors": k2["factors"] if k2 else None,
            "factor_lengths": k2["factor_lengths"] if k2 else None,
            "method": k2["method"] if k2 else "AMBIGUOUS/no chain",
        }
        level_profiles.append(rec)
        if k2 is not None and r["order"] > 1:
            numeric_levels.append(rec)
    if kind == "finite_group" and numeric_levels:
        chosen = numeric_levels[0]
        level_n = 1
    elif numeric_levels:
        chosen = numeric_levels[-1]
        level_n = chosen["n"]
    else:
        chosen = None
        level_n = None
    if chosen:
        k2_0, k2_05, k2_1 = chosen["k2_v2_theta0"], chosen["k2_v2_theta05"], chosen["k2_v2_theta1"]
        order_n = chosen["order"]
        k1_norm = k1 / log2_int(order_n) if order_n > 1 else None
    else:
        k2_0 = k2_05 = k2_1 = None
        k1_norm = None
        order_n = None
        notes.append("AMBIGUOUS: no numeric profile level (trivial/bound)")

    # screening metrics
    screen = compute_screening(rows, finite_by_construction=(kind == "finite_group"),
                               horizon=horizon)
    # ---- four-axis v3 quantities ----
    # axis1: composition-length log rate over levels
    comp_seq = [{"n": lp["n"], "composition_length": lp.get("composition_length"),
                 "cyclic_prime_factors": lp.get("cyclic_prime_factors"),
                 "nonabelian_simple_factors": lp.get("nonabelian_simple_factors")}
                for lp in level_profiles]
    comp_numeric = [(x["n"], x["composition_length"]) for x in comp_seq
                    if x["composition_length"] is not None and x["composition_length"] > 0]
    comp_rate = None
    if comp_numeric:
        w = min(4, len(comp_numeric))
        sub = comp_numeric[-w:]
        if len(sub) >= 2:
            comp_rate = slope([x[0] for x in sub], [math.log2(x[1]) for x in sub])
        elif len(sub) == 1:
            comp_rate = 0.0
    # axis2: approximated class-poorness exponent (class_rate/order_rate, fallback alpha_g)
    alpha_class = None
    if screen.get("class_rate") is not None and screen.get("order_rate") is not None \
            and abs(screen.get("order_rate", 0.0)) > 1e-12:
        alpha_class = screen["class_rate"] / screen["order_rate"]
    elif screen.get("alpha_g") is not None:
        alpha_class = screen["alpha_g"]
    if alpha_class is None and chosen and chosen.get("classes") and chosen.get("order"):
        try:
            alpha_class = math.log(chosen["classes"]) / math.log(chosen["order"])
        except Exception:
            alpha_class = None
    # axis3: states = k1 (already computed)
    # axis4: ball/level quotient generator rank sequence from GAP mingens
    mingen_seq = [{"n": lp["n"], "order": lp.get("order"), "mingens": lp.get("mingens")}
                  for lp in level_profiles]
    mq = [(x["n"], x["mingens"]) for x in mingen_seq
          if x.get("mingens") is not None and x["mingens"] > 0]
    if mq:
        ball_generator_rank, ball_generator_rank_level = mq[-1]
    else:
        ball_generator_rank, ball_generator_rank_level = None, None
    # structural label
    label = spec.get("structural_label")
    label_source = "supplied by seed spec"
    if not label:
        if kind == "finite_group":
            finite = True
            simple_na = bool(chosen and chosen.get("simple") and not chosen.get("solvable"))
            solvable = bool(chosen and chosen.get("solvable"))
        else:
            finite = bool(screen.get("finite"))
            simple_na = bool(finite and chosen and chosen.get("simple") and not chosen.get("solvable"))
            solvable = bool(finite and chosen and chosen.get("solvable"))
            if not finite and screen.get("metabelian") is True:
                label = "solvable"
                label_source = "level-wise metabelian evidence (atlas rule)"
        if not label:
            if finite:
                if simple_na:
                    label = "simple"
                elif solvable:
                    label = "solvable"
                else:
                    label = "finite-other"
            else:
                label = "other"
            label_source = "computed from level structure / evidence-only rule"
    if kind == "mealy":
        mini = minimize_table(spec["transitions"], spec["outputs"], int(spec["alphabet"]))
        k1 = mini["nontrivial_states"]
    # ball census optional
    ball = None
    if spec.get("provided_ball_census") is not None:
        ball = dict(spec["provided_ball_census"])
        ball["provided"] = True
        ball["note_provided"] = "ball census supplied from long-run screening; seed_ingest stored provided metrics"
    elif spec.get("ball_census") and kind == "mealy":
        bc = spec["ball_census"]
        ball = ball_census_mealy(spec["transitions"], spec["outputs"], int(spec["alphabet"]),
                                 int(bc.get("level", 4)), int(bc.get("R", 8)), int(bc.get("cap", 20000)))
    elif spec.get("ball_census") and kind == "finite_group":
        ball = {"status": "SKIPPED", "note": "ball census supported for kind=mealy in this tool"}

    # order/growth text
    ok_orders = [r["order"] for r in rows if r.get("order") is not None]
    if screen.get("finite"):
        order_or_growth = "finite (order=%s)" % (ok_orders[-1] if ok_orders else "?")
    elif screen.get("heuristic_label") == "exponential":
        order_or_growth = "exponential/label=%s (seed screening)" % screen.get("excluded_reason")
    else:
        order_or_growth = "insufficient/other (seed screening: %s)" % screen.get("heuristic_label")

    rec = {
        "name": name,
        "seed_id": spec.get("seed_id", name),
        "family": spec.get("family", "user_seed"),
        "kind": kind,
        "degree": int(spec.get("degree", spec.get("alphabet", 0))),
        "states": int(spec.get("states", len(spec.get("transitions", [])) if kind == "mealy" else len(spec.get("generators", [])))),
        "k1_v2": k1,
        "k1_norm_v2": k1_norm,
        "k2_v2_theta0": k2_0,
        "k2_v2_theta05": k2_05,
        "k2_v2_theta1": k2_1,
        "k3_level": 0,
        "k3": 0.0,
        "structural_label": label,
        "label_source": label_source,
        "level_n": level_n,
        "level_order_n": order_n,
        "order_or_growth": order_or_growth,
        "finite": screen.get("finite"),
        "simple_nonabelian": bool(chosen.get("simple") and not chosen.get("solvable")) if chosen else None,
        "solvable": chosen.get("solvable") if chosen else None,
        "metabelian": screen.get("metabelian"),
        "order_sequence": [r.get("order") for r in rows],
        "class_sequence": [r.get("classes") for r in rows],
        "level_profiles": level_profiles,
        "comp_rate": comp_rate,
        "comp_length_sequence": comp_seq,
        "alpha_class": alpha_class,
        "ball_generator_rank": ball_generator_rank,
        "ball_generator_rank_level": ball_generator_rank_level,
        "ball_generator_rank_sequence": mingen_seq,
        "axis1_comp_rate": comp_rate,
        "axis2_alpha_class": alpha_class,
        "axis3_states": k1,
        "axis4_ball_generator_rank": ball_generator_rank,
        "class_rate": screen.get("class_rate"),
        "class_rate_prev": screen.get("class_rate_prev"),
        "order_rate": screen.get("order_rate"),
        "abelian_rate": screen.get("abelian_rate"),
        "alpha": screen.get("alpha"),
        "alpha_g": screen.get("alpha_g"),
        "alpha_trend": screen.get("alpha_trend"),
        "orbit_ratio": screen.get("orbit_ratio"),
        "heuristic_label": screen.get("heuristic_label"),
        "excluded_reason": screen.get("excluded_reason"),
        "may_be_subexponential": screen.get("may_be_subexponential"),
        "class_regime": screen.get("class_regime"),
        "ball_census": ball,
        "provided_certificates": spec.get("provided_certificates"),
        "notes": "; ".join(notes + ([spec.get("notes")] if spec.get("notes") else [])),
        "source_batch": os.path.relpath(batch_path, ROOT),
        "script_version": SCRIPT_VERSION,
        "atlas_name_collision": name in atlas_names,
        "pilot_name_collision": name in pilot_names,
        "direction_name_collision": name in direction_names,
    }
    det = dict(rec)
    det["input_spec"] = spec
    return rec, det


def main():
    batches = sys.argv[1:] or [DEFAULT_BATCH]
    if len(batches) == 1 and not os.path.exists(batches[0]):
        if os.path.exists(DEFAULT_BATCH):
            batches = [DEFAULT_BATCH]
        else:
            print("seed_ingest: no batch file found; nothing to ingest")
            batches = []
    con = sqlite3.connect(os.path.join(ROOT, "results", "atlas", "atlas.sqlite"))
    atlas_names = set(r[0] for r in con.execute("SELECT name FROM presentation"))
    con.close()
    try:
        pilots = json.load(open(os.path.join(OUT, "extrapolation_pilots.json")))["records"]
    except Exception:
        pilots = []
    pilot_names = set(p["name"] for p in pilots)
    try:
        dirs = json.load(open(os.path.join(OUT, "extrapolation_direction_groups.json")))["records"]
    except Exception:
        dirs = []
    direction_names = set(g["name"] for g in dirs)

    specs = []
    for b in batches:
        with open(b) as fh:
            d = json.load(fh)
        for s in d.get("seeds", d if isinstance(d, list) else []):
            s["_batch"] = b
            specs.append(s)
    for s in specs:
        for k, v in DEFAULTS.items():
            s.setdefault(k, v)
    gap_rows, gap_info = run_gap_profile(specs)
    new_recs = []
    detail_recs = []
    for s in specs:
        r, det = process_seed(s, gap_rows, s["_batch"], atlas_names, pilot_names, direction_names)
        new_recs.append(r)
        detail_recs.append(det)
    # merge into cumulative registry
    reg_path = os.path.join(DATA, "seed_registry.json")
    old = {}
    if os.path.exists(reg_path):
        try:
            with open(reg_path) as fh:
                old = {r["name"]: r for r in json.load(fh)["records"]}
        except Exception:
            old = {}
    now = datetime.now(timezone.utc).isoformat()
    for r in new_recs:
        r["ingested_at"] = now
        old[r["name"]] = r
    registry = [old[k] for k in sorted(old)]
    with open(reg_path, "w") as fh:
        json.dump({"generated_at": now, "script_version": SCRIPT_VERSION,
                   "records": registry}, fh, indent=1)
    with open(os.path.join(DATA, "seed_registry_detail.json"), "w") as fh:
        json.dump({"gap_info": gap_info, "batch_records": detail_recs}, fh, indent=1)

    cols = [
        "seed_id", "name", "family", "kind", "degree", "states",
        "k1_v2", "k1_norm_v2", "k2_v2_theta0", "k2_v2_theta05", "k2_v2_theta1",
        "k3_level", "k3", "structural_label", "level_n", "order_or_growth",
        "finite", "simple_nonabelian", "solvable", "metabelian",
        "order_sequence", "class_sequence",
        "class_rate", "class_rate_prev", "order_rate", "abelian_rate",
        "alpha", "alpha_g", "alpha_trend", "orbit_ratio",
        "heuristic_label", "excluded_reason", "may_be_subexponential", "class_regime",
        "comp_rate", "alpha_class", "axis1_comp_rate", "axis2_alpha_class",
        "axis3_states", "axis4_ball_generator_rank", "ball_generator_rank_level",
        "ball_R", "ball_level", "ball", "types", "beta", "gamma_max", "gamma_mean",
        "margin", "h_type", "notes", "source_batch", "ingested_at", "script_version",
    ]
    csv_rows = []
    for r in registry:
        b = r.get("ball_census") or {}
        row = {k: r.get(k) for k in cols}
        for k in ("ball_R", "ball_level", "ball", "types", "beta", "gamma_max",
                  "gamma_mean", "margin", "h_type"):
            row[k] = b.get(k)
        csv_rows.append(row)
    with open(os.path.join(OUT, "seed_registry_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for row in csv_rows:
            w.writerow({k: ("[" + ",".join(map(str, row[k])) + "]" if isinstance(row[k], list) else row[k]) for k in cols})
    with open(os.path.join(OUT, "seed_registry_v2.json"), "w") as fh:
        json.dump({"schema": cols, "records": registry}, fh, indent=1)

    # ---- update unified seed cloud ----
    with open(os.path.join(DATA, "profiles_v2_full.json")) as fh:
        v2 = json.load(fh)["records"]
    cloud = []
    for r in v2:
        if r["datum_kind"] == "finite_state_automaton" and r["k1_v2"] is not None and r["k2_v2_theta05"] is not None:
            cloud.append({
                "cloud_id": "atlas:%s" % r["group_id"], "name": r["name"], "cohort": "atlas",
                "k1_v2": int(r["k1_v2"]), "k2_v2_theta05": float(r["k2_v2_theta05"]),
                "structural_label": r["structural_label"],
                "class_regime": None, "source_ref": "presentation:%s" % r["group_id"],
                "axis1_comp_rate": None,
                "axis2_alpha_class": r.get("alpha_g"),
                "axis3_states": int(r["k1_v2"]),
                "axis4_ball_generator_rank": None,
            })
    for p in pilots:
        cloud.append({
            "cloud_id": "pilot:%s" % p["pilot_id"], "name": p["name"], "cohort": "pilot",
            "k1_v2": int(p["k1_v2"]), "k2_v2_theta05": float(p["k2_v2_theta05"]),
            "structural_label": p["structural_label"], "class_regime": None,
            "source_ref": "extrapolation_pilots:%s" % p["pilot_id"],
            "axis1_comp_rate": None,
            "axis2_alpha_class": p.get("alpha_g"),
            "axis3_states": int(p["k1_v2"]),
            "axis4_ball_generator_rank": None,
        })
    for g in dirs:
        cloud.append({
            "cloud_id": "direction:%s" % g["name"], "name": g["name"], "cohort": "direction_group",
            "k1_v2": int(g["k1_v2"]), "k2_v2_theta05": float(g["k2_v2_theta05"]),
            "structural_label": g["structural_label"], "class_regime": None,
            "source_ref": "extrapolation_direction_groups:%s" % g["name"],
            "axis1_comp_rate": None,
            "axis2_alpha_class": g.get("alpha_g"),
            "axis3_states": int(g["k1_v2"]),
            "axis4_ball_generator_rank": None,
        })
    for r in registry:
        if r.get("k1_v2") is not None and r.get("k2_v2_theta05") is not None:
            cloud.append({
                "cloud_id": "seed:%s" % r["name"], "name": r["name"], "cohort": "ingested_seed",
                "k1_v2": int(r["k1_v2"]), "k2_v2_theta05": float(r["k2_v2_theta05"]),
                "structural_label": r["structural_label"],
                "class_regime": r.get("class_regime"),
                "source_ref": "seed_registry:%s" % r["name"],
                "axis1_comp_rate": r.get("comp_rate"),
                "axis2_alpha_class": r.get("alpha_class"),
                "axis3_states": int(r["k1_v2"]),
                "axis4_ball_generator_rank": r.get("ball_generator_rank"),
            })

    # cloud geometry/fibers/residuals
    LABELS = ["solvable", "simple", "self-similar-branch", "self-similar-nonbranch", "finite-other", "other"]
    by_label = defaultdict(list)
    for r in cloud:
        by_label[r["structural_label"]].append(r)
    boxes = []
    for label in LABELS:
        pts = by_label.get(label, [])
        if not pts:
            continue
        xs = [float(r["k1_v2"]) for r in pts]
        ys = [float(r["k2_v2_theta05"]) for r in pts]
        boxes.append({"label": label, "min_k1": min(xs), "max_k1": max(xs),
                      "min_k2": min(ys), "max_k2": max(ys),
                      "centroid_k1": sum(xs) / len(xs), "centroid_k2": sum(ys) / len(ys),
                      "count": len(pts)})
    bcols = ["label", "min_k1", "max_k1", "min_k2", "max_k2", "centroid_k1", "centroid_k2", "count"]
    with open(os.path.join(OUT, "seed_cloud_region_boxes_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bcols); w.writeheader()
        for b in boxes:
            w.writerow({k: b[k] for k in bcols})
    with open(os.path.join(OUT, "seed_cloud_region_boxes_v2.json"), "w") as fh:
        json.dump({"schema": bcols, "records": boxes}, fh, indent=1)

    def igap(a0, a1, b0, b1):
        if a1 < b0: return b0 - a1
        if b1 < a0: return a0 - b1
        return 0.0
    sep = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            dx = igap(a["min_k1"], a["max_k1"], b["min_k1"], b["max_k1"])
            dy = igap(a["min_k2"], a["max_k2"], b["min_k2"], b["max_k2"])
            ov = (a["min_k1"] <= b["max_k1"] and b["min_k1"] <= a["max_k1"] and
                  a["min_k2"] <= b["max_k2"] and b["min_k2"] <= a["max_k2"])
            sep.append({"label_a": a["label"], "label_b": b["label"],
                        "min_distance": math.sqrt(dx * dx + dy * dy), "overlap_flag": ov})
    with open(os.path.join(OUT, "seed_cloud_region_separation_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["label_a", "label_b", "min_distance", "overlap_flag"]); w.writeheader()
        for s in sep:
            w.writerow({"label_a": s["label_a"], "label_b": s["label_b"],
                        "min_distance": "%.10f" % s["min_distance"],
                        "overlap_flag": "true" if s["overlap_flag"] else "false"})
    with open(os.path.join(OUT, "seed_cloud_region_separation_v2.json"), "w") as fh:
        json.dump({"schema": ["label_a", "label_b", "min_distance", "overlap_flag"],
                   "records": sep}, fh, indent=1)

    fib_map = defaultdict(list)
    for r in cloud:
        fib_map[(r["k1_v2"], round(r["k2_v2_theta05"], 6))].append(r)
    fibers = []
    for (pk1, pk2), members in sorted(fib_map.items()):
        labels = sorted(set(m["structural_label"] for m in members))
        fibers.append({"profile_k1": pk1, "profile_k2": pk2, "fiber_size": len(members),
                       "group_ids": sorted(m["cloud_id"] for m in members),
                       "mixed_label_flag": len(labels) > 1,
                       "structural_labels": labels,
                       "cohorts": sorted(set(m["cohort"] for m in members))})
    with open(os.path.join(OUT, "seed_cloud_fibers_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["profile_k1", "profile_k2", "fiber_size", "group_ids", "mixed_label_flag"])
        w.writeheader()
        for f in fibers:
            w.writerow({"profile_k1": f["profile_k1"],
                        "profile_k2": "%.6f" % f["profile_k2"],
                        "fiber_size": f["fiber_size"],
                        "group_ids": json.dumps(f["group_ids"]),
                        "mixed_label_flag": "true" if f["mixed_label_flag"] else "false"})
    with open(os.path.join(OUT, "seed_cloud_fibers_v2.json"), "w") as fh:
        json.dump({"schema": ["profile_k1", "profile_k2", "fiber_size", "group_ids", "mixed_label_flag"],
                   "rounding_precision_decimals": 6, "records": fibers}, fh, indent=1)

    # residuals primary weights
    max_k1 = max(r["k1_v2"] for r in cloud)
    w1 = 1.0 / max_k1
    resid = []
    for i, r in enumerate(cloud):
        best = None
        for j, s in enumerate(cloud):
            if i == j:
                continue
            d = math.sqrt(w1 * (r["k1_v2"] - s["k1_v2"]) ** 2 +
                          (r["k2_v2_theta05"] - s["k2_v2_theta05"]) ** 2)
            key = (d, s["cloud_id"])
            if best is None or key < best[0]:
                best = (key, s["cloud_id"])
        dval, nid = (best[0][0], best[1]) if best else (None, None)
        resid.append({"cloud_id": r["cloud_id"], "group_id": r.get("group_id"),
                      "residual": dval, "nearest_neighbor_id": nid,
                      "weights_used": "w1=%.12g;w2=1" % w1})
    vals = sorted(x["residual"] for x in resid if x["residual"] is not None)
    with open(os.path.join(OUT, "seed_cloud_projection_residuals_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["cloud_id", "group_id", "residual", "nearest_neighbor_id", "weights_used"])
        w.writeheader()
        for x in resid:
            w.writerow({**x, "residual": "%.10f" % x["residual"] if x["residual"] is not None else ""})
    with open(os.path.join(OUT, "seed_cloud_projection_residuals_v2.json"), "w") as fh:
        json.dump({"records": resid,
                   "weights": {"w1": w1, "w2": 1.0, "max_k1": max_k1}}, fh, indent=1)
    with open(os.path.join(OUT, "seed_cloud_v2.csv"), "w", newline="") as fh:
        cols_cloud = ["cloud_id", "name", "cohort", "k1_v2", "k2_v2_theta05", "structural_label",
                      "class_regime", "source_ref", "axis1_comp_rate", "axis2_alpha_class",
                      "axis3_states", "axis4_ball_generator_rank"]
        w = csv.DictWriter(fh, fieldnames=cols_cloud); w.writeheader(); w.writerows(cloud)
    with open(os.path.join(OUT, "seed_cloud_v2.json"), "w") as fh:
        json.dump({"schema": cols_cloud, "records": cloud}, fh, indent=1)

    mixed = [f for f in fibers if f["mixed_label_flag"]]
    summary = {
        "generated_at": now,
        "script_version": SCRIPT_VERSION,
        "batch_files": [os.path.relpath(b, ROOT) for b in batches],
        "batch_seed_count": len(new_recs),
        "registry_total": len(registry),
        "seed_cloud_rows": len(cloud),
        "seed_cloud_cohorts": {c: sum(1 for r in cloud if r["cohort"] == c)
                               for c in sorted(set(r["cohort"] for r in cloud))},
        "seed_cloud_distinct_points": len(fibers),
        "seed_cloud_mixed_fibers": len(mixed),
        "seed_cloud_mixed_fiber_list": [{"profile_k1": f["profile_k1"], "profile_k2": f["profile_k2"],
                                         "fiber_size": f["fiber_size"],
                                         "structural_labels": f["structural_labels"]}
                                        for f in mixed],
        "seed_cloud_region_boxes": boxes,
        "seed_cloud_region_overlaps": [s for s in sep if s["overlap_flag"]],
        "seed_cloud_projection": {
            "n": len(vals), "median": vals[len(vals) // 2] if vals else None,
            "max": max(vals) if vals else None, "w1": w1, "w2": 1.0,
        },
        "gap_info": gap_info,
        "new_seed_names": [r["name"] for r in new_recs],
        "new_seed_class_regimes": {r["name"]: r["class_regime"] for r in new_recs},
        "new_seed_structural_labels": {r["name"]: r["structural_label"] for r in new_recs},
        "new_seed_profiles": {r["name"]: [r["k1_v2"], r["k2_v2_theta05"]] for r in new_recs},
    }
    with open(os.path.join(DATA, "seed_cloud_summary_v2.json"), "w") as fh:
        json.dump(summary, fh, indent=1)

    # validation report
    val = {
        "generated_at": now,
        "batch_seed_count": len(new_recs),
        "profiles_recomputed": sum(1 for r in new_recs if r["k1_v2"] is not None),
        "profile_missing": [r["name"] for r in new_recs if r["k1_v2"] is None or r["k2_v2_theta05"] is None],
        "name_collisions": {
            "atlas": [r["name"] for r in new_recs if r["atlas_name_collision"]],
            "pilots": [r["name"] for r in new_recs if r["pilot_name_collision"]],
            "directions": [r["name"] for r in new_recs if r["direction_name_collision"]],
        },
        "seed_cloud_rows": len(cloud),
        "seed_cloud_distinct_points": len(fibers),
        "seed_cloud_mixed_fibers": len(mixed),
        "new_seed_profiles": summary["new_seed_profiles"],
        "new_seed_regimes": summary["new_seed_class_regimes"],
        "gap_info": gap_info,
        "direction_validation_script": "scripts/extrapolate_directions.py rerun after ingestion in run_all.sh",
    }
    with open(os.path.join(OUT, "seed_validation_report.json"), "w") as fh:
        json.dump(val, fh, indent=1)
    print("seed_ingest: batch=%d total_registry=%d; cloud=%d points=%d mixed=%d; profiles=%s; GAP exit=%s" % (
        len(new_recs), len(registry), len(cloud), len(fibers), len(mixed),
        summary["new_seed_profiles"], gap_info["gap_exit"]))


if __name__ == "__main__":
    main()
