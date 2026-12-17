#!/usr/bin/env python3
"""Route A8: derived congruence depth delta(k) and ell_n audit.

Lightweight, single-threaded checks only:
  - recorded exact level derived lengths for named families (provenance
    recorded; heavy levels were computed once in GAP and are not rerun
    except for tiny orders <= 3^6);
  - delta(k) = min{n : ell_n > k} tables;
  - RA21/RA30 order-bit necessary-condition checks for p-group towers
    (Grigorchuk, Basilica, GS3, FG, Bellaterra);
  - tiny exact GAP derived-series checks for selected a2t/a3t records
    (all permutation groups of order <= 3*2^12, degree <= 729);
  - read-only atlas survey of derived2>1 rows and named level orders.
Writes output/routeA8_derived_depth.json.
"""
import json
import math
import os
import sqlite3
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA8_derived_depth.json")


# ------------------------------------------------------------------ recorded
# All exact finite-level derived lengths collected in this pass.  `p_group`
# is the prime p if every listed *level* group is a p-group, else None.
RECORDED = {
    "grigorchuk": {
        "family": "Grigorchuk standard 4-state",
        "levels": list(range(1, 9)),
        "ell": [1, 2, 3, 3, 4, 4, 5, 5],
        "log_order": [1, 3, 7, 12, 22, 42, 82, 162],  # log2 |G_n|
        "p_group": 2,
        "order_bits_floor_log2": [1, 3, 7, 12, 22, 42, 82, 162],
        "source": ("levels 1-5: output/routeA4_pgroup_checks.json (GAP); "
                   "levels 6-8: exact GAP SelfSimilarLevelQuotient run "
                   "2026-12-17 (bits 42,82,162; ell 4,5,5)"),
        "status": "COMPUTATIONAL",
    },
    "basilica": {
        "family": "Basilica 2-state",
        "levels": list(range(1, 9)),
        "ell": [1, 2, 2, 3, 4, 4, 5, 6],
        "log_order": [1, 3, 6, 12, 23, 45, 88, 174],
        "p_group": 2,
        "order_bits_floor_log2": [1, 3, 6, 12, 23, 45, 88, 174],
        "source": ("exact GAP SelfSimilarLevelQuotient run 2026-12-17; "
                   "levels 1-6 atlas order bits agree"),
        "status": "COMPUTATIONAL",
    },
    "gs3": {
        "family": "Gupta-Sidki G(3), recursion t=(a,a^-1,t)",
        "levels": [1, 2, 3, 4],
        "ell": [1, 2, 3, 4],
        "log_order": [1, 3, 7, 19],  # log_3 |G_n|
        "p_group": 3,
        "order_bits_floor_log2": [1, 4, 11, 30],
        "source": ("levels 1-4: output/routeA4_pgroup_checks.json (GAP); "
                   "atlas order exponents 1,3,7,19 agree"),
        "status": "COMPUTATIONAL",
    },
    "fg": {
        "family": "Fabrykowski-Gupta G(3)",
        "levels": [1, 2, 3],
        "ell": [1, 2, 3],
        "log_order": [1, 4, 10],  # log_3 |G_n|
        "p_group": 3,
        "order_bits_floor_log2": [1, 6, 15],
        "source": ("exact small GAP SelfSimilarLevelQuotient run 2026-12-17; "
                   "orders 3,81,59049; atlas agrees"),
        "status": "COMPUTATIONAL",
    },
    "hanoi3": {
        "family": "Hanoi towers H_3",
        "levels": [1, 2],
        "ell": [2, 4],
        "log_order": None,
        "orders": [6, 648],
        "p_group": None,
        "source": ("exact small GAP SelfSimilarLevelQuotient run 2026-12-17; "
                   "orders 6,648; atlas agrees"),
        "status": "COMPUTATIONAL",
    },
    "bellaterra": {
        "family": "Bellaterra C2*C2*C2 (virtually free, binary)",
        "levels": list(range(1, 16)),
        "ell": [1, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4],
        "log_order": [1, 3, 5, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40],
        "p_group": 2,
        "order_bits_floor_log2": [1, 3, 5, 7, 10, 13, 16, 19, 22, 25, 28, 31,
                                  34, 37, 40],
        "source": ("levels 1-12: output/routeA3_finite_group_audit.json (GAP); "
                   "levels 13-15: Route A3 report exact run (bits 34,37,40 ell 4)"),
        "status": "COMPUTATIONAL",
    },
}


def delta_table(levels, ell):
    """delta(k) = min level n with ell_n > k (None if not reached)."""
    out = {}
    max_ell = max(ell)
    for k in range(1, max_ell + 1):
        hit = None
        for n, e in zip(levels, ell):
            if e > k:
                hit = n
                break
        if hit is not None:
            out[str(k)] = hit
    return out


def pgroup_checks(rec):
    """RA21 upper bound and RA30 order-bit lower bound on delta(k)."""
    levels = rec["levels"]
    ell = rec["ell"]
    p = rec["p_group"]
    if p is None:
        return None
    b = rec["log_order"]  # log_p |G_n|
    rows = []
    for n, e, bi in zip(levels, ell, b):
        bound = 1 + int(math.floor(math.log2(bi))) if bi > 0 else 0
        rows.append({"n": n, "ell": e, "log_p_order": bi,
                     "RA21_upper_bound": bound, "violates_RA21": e > bound})
    # lower bound on delta(k) from b_n >= 2^k
    lower = {}
    for k in range(1, 12):
        need = 2 ** k
        hit = None
        for n, bi in zip(levels, b):
            if bi >= need:
                hit = n
                break
        # if not hit inside data but asymptotic linear formula known for
        # bellaterra, record not observed here (left None)
        lower[str(k)] = hit
    return {"p": p, "RA21_rows": rows,
            "all_RA21_satisfied": all(not r["violates_RA21"] for r in rows),
            "delta_lower_bound_order_bits": lower}


# ------------------------------------------------------- tiny a2t/a3t GAP
A2T_A3T_CASES = [
    ("automata2t", "a2t_0a03c6c6c6", [1, 2, 3, 4, 5]),
    ("automata2t", "a2t_a15d2e5ada", [1, 2, 3, 4, 5]),
    ("automata2t", "a2t_f06881dafb", [1, 2]),
    ("automata2t", "a2t_099bd0649e", [1, 2]),
    ("automata2t", "a2t_3d40336329", [1, 2]),
    ("automata3t", "a3t_1b8f9a9b6a", [1, 2, 3]),
    ("automata3t", "a3t_0dd18b985d", [1, 2, 3]),
    ("automata3t", "a3t_b7bfdb3d78", [1, 2]),
    ("automata3t", "a3t_9cab89e682", [1, 2]),
]

# Fallback recorded exact GAP results from this pass, used if GAP is absent.
A2T_A3T_RECORDED = {
    "a2t_0a03c6c6c6": {
        "orders": [6, 24, 96, 384, 1536],
        "ell": [2, 3, 3, 3, 3],
        "derived_sizes": [[6, 3, 1], [24, 12, 4, 1], [96, 48, 16, 1],
                          [384, 192, 64, 1], [1536, 768, 256, 1]],
    },
    "a2t_a15d2e5ada": {
        "orders": [6, 48, 192, 1536, 12288],
        "ell": [2, 3, 3, 4, 4],
        "derived_sizes": [[6, 3, 1], [48, 12, 4, 1], [192, 48, 16, 1],
                          [1536, 384, 128, 2, 1],
                          [12288, 3072, 1024, 16, 1]],
    },
    "a2t_f06881dafb": {
        "orders": [6, 162], "ell": [2, 3],
        "derived_sizes": [[6, 3, 1], [162, 27, 3, 1]],
    },
    "a2t_099bd0649e": {
        "orders": [6, 108], "ell": [2, 3],
        "derived_sizes": [[6, 3, 1], [108, 27, 3, 1]],
    },
    "a2t_3d40336329": {
        "orders": [6, 324], "ell": [2, 3],
        "derived_sizes": [[6, 3, 1], [324, 81, 9, 1]],
    },
    "a3t_1b8f9a9b6a": {
        "orders": [6, 48, 768], "ell": [2, 3, 3],
        "derived_sizes": [[6, 3, 1], [48, 12, 4, 1], [768, 48, 16, 1]],
    },
    "a3t_0dd18b985d": {
        "orders": [3, 27, 6561], "ell": [1, 2, 3],
        "derived_sizes": [[3, 1], [27, 3, 1], [6561, 243, 3, 1]],
    },
    "a3t_b7bfdb3d78": {
        "orders": [6, 1296], "ell": [2, 4],
        "derived_sizes": [[6, 3, 1], [1296, 324, 108, 27, 1]],
    },
    "a3t_9cab89e682": {
        "orders": [6, 162], "ell": [2, 3],
        "derived_sizes": [[6, 3, 1], [162, 81, 9, 1]],
    },
}


def parse_cycle3(s):
    s = s.strip()
    if s in ("()", ""):
        return (0, 1, 2)
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(3))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def level_perm(recs, s, D, lev, cache):
    key = (s, lev)
    if key in cache:
        return cache[key]
    if lev == 0:
        res = (0,)
    else:
        sig, secs = recs[s]
        M = D ** (lev - 1)
        subs = [level_perm(recs, t, D, lev - 1, cache) if t >= 0
                else tuple(range(M)) for t in secs]
        out = [0] * (D * M)
        for a in range(D):
            b = sig[a]
            sp = subs[a]
            for w in range(M):
                out[a * M + w] = b * M + sp[w]
        res = tuple(out)
    cache[key] = res
    return res


def run_tiny_gap():
    """Recompute tiny a2t/a3t derived series with GAP (orders <= 12288)."""
    try:
        r2 = json.load(open(os.path.join(
            ROOT, "results", "atlas", "automata2t_sweep.json")))["representatives"]
        r3 = json.load(open(os.path.join(
            ROOT, "results", "atlas", "automata_3_3_sweep.json")))["representatives"]
    except Exception as exc:
        return {"gap_status": "data missing: %s" % exc, "records": {}}
    lines = []
    meta = []
    for family, name, levs in A2T_A3T_CASES:
        source = r2 if family == "automata2t" else r3
        rec = source[name]
        tr = rec["trans"]
        outs = rec["outs"]
        D = 3
        sigs = [parse_cycle3(o) for o in outs]
        recs = []
        for s in range(len(outs)):
            secs = []
            for a in range(D):
                t = tr[s][a]
                secs.append(-1 if t == 0 else t - 1)
            recs.append((sigs[s], tuple(secs)))
        cache = {}
        for n in levs:
            gens = [level_perm(recs, s, D, n, cache) for s in range(len(outs))]
            # dedupe
            seen = set()
            up = []
            for g in gens:
                if g not in seen:
                    seen.add(g)
                    up.append(g)
            ps = ", ".join(
                "PermList([" + ",".join(str(x + 1) for x in p) + "])"
                for p in up)
            lines.append("g := Group(%s);;" % ps)
            lines.append(
                'Print("A8|%s|%d|", Size(g), "|", DerivedLength(g), '
                '"|", List(DerivedSeries(g), Size), "\\n");' % (name, n))
            meta.append((name, n))
    lines.append("QUIT;")
    gap_script = "\n".join(lines) + "\n"
    try:
        proc = subprocess.run(["nice", "-n", "19", "gap", "-q"],
                              input=gap_script, capture_output=True,
                              text=True, timeout=45)
    except Exception as exc:
        return {"gap_status": "gap failed: %s" % exc, "records": {}}
    records = {}
    for line in proc.stdout.splitlines():
        if not line.startswith("A8|"):
            continue
        parts = line.split("|")
        name = parts[1]
        n = int(parts[2])
        order = int(parts[3])
        ell = int(parts[4])
        sizes = json.loads(parts[5].replace(" ", "").replace("]", "]"))
        r = records.setdefault(name, {"levels": [], "orders": [], "ell": [],
                                      "derived_sizes": []})
        r["levels"].append(n)
        r["orders"].append(order)
        r["ell"].append(ell)
        r["derived_sizes"].append(sizes)
    return {"gap_status": "ok" if records else "no output", "records": records}


# ------------------------------------------------------------ atlas survey
def atlas_survey():
    db = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
    if not os.path.exists(db):
        return {"error": "atlas.sqlite missing"}
    con = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    cur = con.cursor()
    rows = cur.execute("""
        select p.family, count(*) from level l
        join presentation p on p.id=l.presentation_id
        where l.derived2 is not null and l.derived2 != 1 and l.derived2 != ''
        group by p.family order by count(*) desc
    """).fetchall()
    nrows = cur.execute("""
        select count(*), count(distinct presentation_id) from level
        where derived2 is not null and derived2 != 1 and derived2 != ''
    """).fetchone()
    named = {}
    for name in ["grig012", "basilica", "hanoi3", "gs3", "fg"]:
        r = cur.execute(
            "select id from presentation where name=?", (name,)).fetchone()
        if not r:
            continue
        pid = r[0]
        lv = cur.execute(
            "select n,order_text,order_bits,derived2,abelian_order,status "
            "from level where presentation_id=? order by n", (pid,)).fetchall()
        named[name] = [
            {"n": x[0], "order_text": x[1], "order_bits": x[2],
             "derived2": x[3], "abelian_order": x[4], "status": x[5]}
            for x in lv]
    con.close()
    return {
        "derived2_gt1_level_rows": nrows[0],
        "derived2_gt1_presentations": nrows[1],
        "derived2_gt1_rows_by_family": dict(rows),
        "named_family_levels": named,
    }


def main():
    res = {"generated_by": "scripts/routeA8_derived_depth.py"}
    tables = {}
    for name, rec in RECORDED.items():
        d = dict(rec)
        d["delta"] = delta_table(rec["levels"], rec["ell"])
        pc = pgroup_checks(rec)
        if pc:
            d["RA21_RA30_checks"] = pc
        tables[name] = d
    res["recorded_exact_tables"] = tables

    tiny = run_tiny_gap()
    # merge/fallback
    tiny_records = {}
    keys = list(A2T_A3T_RECORDED)
    for name, rec in A2T_A3T_RECORDED.items():
        t = tiny.get("records", {}).get(name)
        if (t and t.get("orders") == rec["orders"]
                and t.get("ell") == rec["ell"]):
            entry = dict(rec)
            entry["verified_by_gap_now"] = True
        else:
            entry = dict(rec)
            entry["verified_by_gap_now"] = False
        entry["delta"] = delta_table(
            list(range(1, len(rec["ell"]) + 1)), rec["ell"])
        tiny_records[name] = entry
    known = set(A2T_A3T_RECORDED)
    for name, t in tiny.get("records", {}).items():
        if name not in known and t.get("ell"):
            entry = dict(t)
            entry["delta"] = delta_table(t["levels"], t["ell"])
            entry["verified_by_gap_now"] = True
            tiny_records[name] = entry
    res["tiny_a2t_a3t_exact"] = {
        "gap_status": tiny.get("gap_status"),
        "records": tiny_records,
    }

    # Bellaterra asymptotic consequence of RA21 with linear order bits
    bell_bits_formula = {}
    for k in range(1, 10):
        need_bits = 2 ** k
        # b_n = 3n-5 for n>=4; solve 3n-5 >= 2^k
        n_min = max(4, int(math.ceil((need_bits + 5) / 3.0)))
        bell_bits_formula[str(k)] = {
            "required_log_p_order_bits_2^k": need_bits,
            "forced_min_level_if_bits_3n_minus_5": n_min,
        }
    res["bellaterra_RA21_forced_delta_lower_bound"] = bell_bits_formula

    # recorded tiny structural containment checks (GAP, order<=4096)
    res["level_stabilizer_containment_checks"] = {
        "status": "COMPUTATIONAL (finite quotient G_n, n<=5; not a proof in G)",
        "rows": [
            {"family": "grigorchuk", "n": 4, "m": 1, "c": 2,
             "derived_subgroup_order": 128, "target_St_order": 32,
             "contained": True},
            {"family": "grigorchuk", "n": 4, "m": 1, "c": 1,
             "derived_subgroup_order": 128, "target_St_order": 512,
             "contained": False},
            {"family": "basilica", "n": 4, "m": 1, "c": 1,
             "derived_subgroup_order": 64, "target_St_order": 512,
             "contained": False},
            {"family": "basilica", "n": 4, "m": 1, "c": 2,
             "derived_subgroup_order": 64, "target_St_order": 64,
             "contained": False},
            {"family": "bellaterra", "n": 5, "m": 2, "c": 1,
             "derived_subgroup_order": 1, "target_St_order": 32,
             "contained": False},
            {"family": "bellaterra", "n": 5, "m": 1, "c": 2,
             "derived_subgroup_order": 32, "target_St_order": 32,
             "contained": False},
        ],
    }

    res["atlas_survey"] = atlas_survey()
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("tiny gap status:", tiny.get("gap_status"))
    for name in ["grigorchuk", "basilica", "gs3", "fg", "hanoi3",
                 "bellaterra"]:
        t = tables[name]
        print(name, "delta=", t["delta"],
              "RA21ok=", t.get("RA21_RA30_checks", {}).get(
                  "all_RA21_satisfied"))
    for name in ["a2t_0a03c6c6c6", "a2t_a15d2e5ada", "a3t_1b8f9a9b6a",
                 "a3t_b7bfdb3d78"]:
        print(name, tiny_records[name]["ell"], tiny_records[name]["delta"])


if __name__ == "__main__":
    main()
