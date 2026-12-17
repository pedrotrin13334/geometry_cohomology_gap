#!/usr/bin/env python3
"""Route A4 (A-G5): exact finite p-group and p-automaton checks.

Covers:
 1. Sylow p-subgroups W_n of Aut(T_n^{(p)}) = Sylow p-subgroup of S_{p^n}:
    - exact enumeration of all cycle types for (p,n) = (2,1..4), (3,1..2)
      and comparison with the p-ary partition count b_p(p^n) (PROVED
      equality in report);
    - GAP order/exponent/derived length/rank for the same small n.
 2. Named p-group automata level quotients (GAP + FR):
    - Grigorchuk 2-group, levels 1..4 full cycle-type census (level 5
      order/exponent/derived length only);
    - Gupta-Sidki G(3), levels 1..3 full cycle-type census (level 4
      order/exponent/derived length only).
 3. Transitive p-groups of degrees 8, 9 (exhaustive) and filtered
    degree 16 (order <= 4096, generator rank <= 3): exact derived
    length, exponent, generator rank and cycle-type count.
 4. Small p-group census (SmallGroups): p=2 order <= 2^7, p=3 order
    <= 3^6, derived length vs exponent.
 5. Regular action of the order-27 exponent-3 Heisenberg group (tau=2)
    as an explicit finite-level regular-like obstruction.

Writes output/routeA4_pgroup_checks.json.
"""
import itertools
import json
import math
import os
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA4_pgroup_checks.json")


# ---------------------------------------------------------------- partition
def p_power_partition_count(p, N):
    """Number of partitions of N into powers of p (including 1)."""
    coins = []
    q = 1
    while q <= N:
        coins.append(q)
        q *= p
    dp = [0] * (N + 1)
    dp[0] = 1
    for c in coins:
        for s in range(c, N + 1):
            dp[s] += dp[s - c]
    return dp[N]


def partition_bounds(p, n):
    """Elementary lower/upper bounds for b_p(p^n) proved in report."""
    m = n // 2
    lower = p ** (m * (m - 1) // 2)
    upper = p ** ((n + 1) * (n + 2) // 2)
    return lower, upper


# ------------------------------------------------------- W_n enumeration
def cycle_type_perm(perm):
    N = len(perm)
    seen = [False] * N
    counts = {}
    for i in range(N):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                l += 1
            counts[l] = counts.get(l, 0) + 1
    return tuple(sorted(counts.items()))


def wreath_sylow_elements(p, n):
    """Generate all permutations of W_n = C_p wr ... wr C_p (regular
    wreath with top C_p), acting on p^n leaves."""
    # W_0 = trivial on 1 point
    elems = [tuple([0])]
    for _lev in range(1, n + 1):
        M = len(elems[0])
        new = []
        for shift in range(p):
            for secs in itertools.product(range(len(elems)), repeat=p):
                perm = [0] * (p * M)
                for a in range(p):
                    b = (a + shift) % p
                    sec = elems[secs[a]]
                    base_src = a * M
                    base_dst = b * M
                    for w in range(M):
                        perm[base_src + w] = base_dst + sec[w]
                new.append(tuple(perm))
        elems = new
    return elems


def sylow_census():
    out = []
    specs = [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2)]
    for p, n in specs:
        elems = wreath_sylow_elements(p, n)
        N = p ** n
        types = set()
        for perm in elems:
            types.add(cycle_type_perm(perm))
        bp = p_power_partition_count(p, N)
        lo, hi = partition_bounds(p, n)
        out.append({
            "p": p,
            "n": n,
            "degree": N,
            "group_order": len(elems),
            "expected_order": p ** ((N - 1) // (p - 1)),
            "tau_enum": len(types),
            "poly_partition_count": bp,
            "tau_equals_partitions": len(types) == bp,
            "partition_lower_bound": lo,
            "partition_upper_bound": hi,
            "partition_within_elementary_bounds": lo <= bp <= hi,
            "regular_action_tau": n + 1,
        })
    return out


# --------------------------------------------------------------- GAP calls
def run_gap(script_text, timeout=300):
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script_text)
        path = fh.name
    try:
        proc = subprocess.run(
            ["gap", "-q", "-b", path],
            cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        return proc.stdout
    finally:
        os.unlink(path)


GAP_PREAMBLE = r'''
cycType := function(p, deg)
  local lens, i, j, l, seen;
  seen := []; lens := [];
  for i in [1..deg] do
    if not i in seen then
      j := i; l := 0;
      while not j in seen do
        AddSet(seen, j);
        j := j^p;
        l := l + 1;
      od;
      Add(lens, l);
    fi;
  od;
  Sort(lens);
  return lens;
end;;
'''

GAP_W = GAP_PREAMBLE + r'''
for pe in [[2,1],[2,2],[2,3],[2,4],[3,1],[3,2],[3,3]] do
  p := pe[1]; n := pe[2];
  if p = 3 and n > 2 then continue; fi;
  W := SylowSubgroup(SymmetricGroup(p^n), p);;
  Print("W\t", p, "\t", n, "\t", Size(W), "\t", Exponent(W), "\t",
        DerivedLength(W), "\t", Length(MinimalGeneratingSet(W)), "\n");
od;
QUIT;
'''

GAP_NAMED = GAP_PREAMBLE + r'''
LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
probe := function(tag, G, n, p, deg, full)
  local gens, perms, P, cls, types, Q;
  gens := GeneratorsOfGroup(G);
  perms := List(gens, g -> ActivityPerm(g, n));
  P := Group(perms);
  if full then
    cls := ConjugacyClasses(P);
    types := Set(List(cls, c -> cycType(Representative(c), deg)));
    Print("NAMED\t", tag, "\t", n, "\t", deg, "\t", p, "\t", Size(P), "\t",
          Exponent(P), "\t", DerivedLength(P), "\t", Length(cls), "\t",
          Length(types), "\t", "FULL", "\n");
  else
    Q := SelfSimilarLevelQuotient(G, n);
    Print("NAMED\t", tag, "\t", n, "\t", deg, "\t", p, "\t", Size(Q), "\t",
          Exponent(Q), "\t", DerivedLength(Q), "\t", -1, "\t", -1, "\t",
          "PCOLINE", "\n");
  fi;
end;;
G := GrigorchukGroup;;
for n in [1,2,3,4] do probe("grigorchuk", G, n, 2, 2^n, true); od;
probe("grigorchuk", G, 5, 2, 32, false);
H := GuptaSidkiGroups(3);;
for n in [1,2,3] do probe("gs3", H, n, 3, 3^n, true); od;
probe("gs3", H, 4, 3, 81, false);
QUIT;
'''

GAP_TRANSITIVE = GAP_PREAMBLE + r'''
for spec in [[8,2,0,0],[9,3,0,0],[16,2,4096,3]] do
  d := spec[1]; p := spec[2]; maxord := spec[3]; maxrank := spec[4];
  all := AllTransitiveGroups(DegreeAction, d);;
  praw := Filtered(all, IsPGroup);;
  pg := Filtered(praw, g ->
                 (maxord = 0 or Size(g) <= maxord) and
                 (maxrank = 0 or Length(MinimalGeneratingSet(g)) <= maxrank));;
  Print("TRANS_HEAD\t", d, "\t", p, "\t", Length(all), "\t", Length(praw),
        "\t", Length(pg), "\t", maxord, "\t", maxrank, "\n");
  for g in pg do
    cls := ConjugacyClasses(g);
    types := Set(List(cls, c -> cycType(Representative(c), d)));
    Print("TRANS\t", d, "\t", p, "\t", TransitiveIdentification(g), "\t",
          Size(g), "\t", Exponent(g), "\t", DerivedLength(g), "\t",
          Length(MinimalGeneratingSet(g)), "\t", Length(types), "\n");
  od;
od;
QUIT;
'''

GAP_TINY = GAP_PREAMBLE + r'''
# regular action of the order-27 exponent-3 Heisenberg group
h := First(AllTransitiveGroups(DegreeAction, 9),
           g -> Size(g) = 27 and Exponent(g) = 3);;
iso := RegularActionHomomorphism(h);;
R := Image(iso);;
cls := ConjugacyClasses(R);;
types := Set(List(cls, c -> cycType(Representative(c), 27)));;
Print("REG27\t", Size(R), "\t", Exponent(R), "\t", DerivedLength(R), "\t",
      Length(types), "\n");
# smallest 2-group of derived length 3 found in the small census
sg := SmallGroup(128, 134);;
Print("SG128_134\t", Size(sg), "\t", Exponent(sg), "\t",
      DerivedLength(sg), "\t", Length(MinimalGeneratingSet(sg)), "\n");
for pe in [[2,7],[3,6]] do
  p := pe[1]; maxe := pe[2];
  for e in [1..maxe] do
    ord := p^e;
    n := NumberSmallGroups(ord);
    maxdl := 0; minexp := 99; exid := 0; bad_bound := 0;
    for i in [1..n] do
      g := SmallGroup(ord, i);
      dl := DerivedLength(g);
      a := LogInt(Exponent(g), p);
      if ord < p^(2*dl - 1) then bad_bound := bad_bound + 1; fi;
      if dl > maxdl then maxdl := dl; minexp := a; exid := i;
      elif dl = maxdl and a < minexp then minexp := a; exid := i; fi;
    od;
    Print("SMALL\t", p, "\t", ord, "\t", e, "\t", n, "\t", maxdl, "\t",
          minexp, "\t", exid, "\t", bad_bound, "\n");
  od;
od;
QUIT;
'''


def parse_w(stdout):
    rows = []
    for line in stdout.splitlines():
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 7 and parts[0] == "W":
            rows.append({
                "p": int(parts[1]), "n": int(parts[2]),
                "order": int(parts[3]), "exponent": int(parts[4]),
                "exponent_log_p": int(round(math.log(int(parts[4]),
                                                       int(parts[1])))),
                "derived_length": int(parts[5]),
                "generator_rank": int(parts[6]),
            })
    return rows


def parse_named(stdout):
    rows = []
    for line in stdout.splitlines():
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 11 and parts[0] == "NAMED":
            p = int(parts[4])
            order = int(parts[5])
            expv = int(parts[6])
            dl = int(parts[7])
            cls = int(parts[8])
            tau = int(parts[9])
            order_log = None
            q = order
            cnt = 0
            while q % p == 0:
                q //= p
                cnt += 1
            if q == 1:
                order_log = cnt
            exp_log = int(round(math.log(expv, p))) if expv > 0 else 0
            rows.append({
                "group": parts[1], "level": int(parts[2]),
                "degree": int(parts[3]), "p": p,
                "order": order, "order_log_p": order_log,
                "exponent": expv, "exponent_log_p": exp_log,
                "derived_length": dl,
                "class_count": None if cls < 0 else cls,
                "cycle_types_full": None if tau < 0 else tau,
                "regular_action_tau": exp_log + 1,
                "census_mode": parts[10],
            })
    for r in rows:
        r["partition_upper"] = p_power_partition_count(r["p"], r["degree"])
    return rows


def parse_transitive(stdout):
    heads = []
    records = []
    for line in stdout.splitlines():
        parts = line.rstrip("\n").split("\t")
        if not parts:
            continue
        if parts[0] == "TRANS_HEAD" and len(parts) >= 8:
            heads.append({
                "degree": int(parts[1]), "p": int(parts[2]),
                "catalog_total": int(parts[3]),
                "unfiltered_pgroups": int(parts[4]),
                "filtered_pgroups": int(parts[5]),
                "order_cap": int(parts[6]), "rank_cap": int(parts[7]),
            })
        elif parts[0] == "TRANS" and len(parts) >= 9:
            records.append({
                "degree": int(parts[1]), "p": int(parts[2]),
                "id": int(parts[3]), "order": int(parts[4]),
                "exponent": int(parts[5]),
                "derived_length": int(parts[6]),
                "generator_rank": int(parts[7]),
                "cycle_types": int(parts[8]),
            })
    # derive exponent log and group by degree/dl
    for r in records:
        p = r["p"]
        q = r["order"]
        cnt = 0
        while q % p == 0:
            q //= p
            cnt += 1
        r["order_log_p"] = cnt
        q = r["exponent"]
        ec = 0
        while q % p == 0:
            q //= p
            ec += 1
        r["exponent_log_p"] = ec
        r["regular_action_tau"] = ec + 1
        r["cycle_types_ge_regular"] = r["cycle_types"] >= ec + 1
        r["cycle_types_le_partition"] = (
            r["cycle_types"] <= p_power_partition_count(p, r["degree"]))
        r["dl_le_depth"] = r["derived_length"] <= int(round(
            math.log(r["degree"], p)))
    return heads, records


def summarize_transitive(heads, records):
    summaries = []
    for h in heads:
        d = h["degree"]
        sub = [r for r in records if r["degree"] == d]
        by_dl = {}
        for r in sub:
            k = str(r["derived_length"])
            e = by_dl.setdefault(k, {
                "count": 0, "min_tau": None, "min_example": None,
                "max_tau": 0,
            })
            e["count"] += 1
            e["max_tau"] = max(e["max_tau"], r["cycle_types"])
            if e["min_tau"] is None or r["cycle_types"] < e["min_tau"]:
                e["min_tau"] = r["cycle_types"]
                e["min_example"] = {
                    "id": r["id"], "order": r["order"],
                    "order_log_p": r["order_log_p"],
                    "exponent_log_p": r["exponent_log_p"],
                    "generator_rank": r["generator_rank"],
                    "cycle_types": r["cycle_types"],
                }
        summaries.append({
            **h,
            "records_included": len(sub),
            "by_derived_length": by_dl,
            "violations_cycle_ge_regular": sum(
                1 for r in sub if not r["cycle_types_ge_regular"]),
            "violations_cycle_le_partition": sum(
                1 for r in sub if not r["cycle_types_le_partition"]),
            "violations_dl_le_depth": sum(
                1 for r in sub if not r["dl_le_depth"]),
        })
    return summaries


def parse_tiny(stdout):
    reg27 = None
    sg128_134 = None
    small = []
    for line in stdout.splitlines():
        parts = line.rstrip("\n").split("\t")
        if not parts:
            continue
        if parts[0] == "REG27" and len(parts) >= 5:
            reg27 = {
                "order": int(parts[1]), "exponent": int(parts[2]),
                "derived_length": int(parts[3]),
                "cycle_types_regular": int(parts[4]),
                "degree": 27,
            }
        elif parts[0] == "SG128_134" and len(parts) >= 5:
            sg128_134 = {
                "order": int(parts[1]), "exponent": int(parts[2]),
                "derived_length": int(parts[3]),
                "generator_rank": int(parts[4]),
            }
        elif parts[0] == "SMALL" and len(parts) >= 9:
            small.append({
                "p": int(parts[1]), "order": int(parts[2]),
                "order_log_p": int(parts[3]), "num_groups": int(parts[4]),
                "max_derived_length": int(parts[5]),
                "min_exponent_log_at_maxdl": int(parts[6]),
                "example_smallgroup_id": int(parts[7]),
                "order_bound_violations": int(parts[8]),
            })
    return reg27, sg128_134, small


def main():
    result = {"generated_by": "scripts/routeA4_pgroup_checks.py"}

    print("enumerating small W_n ...", flush=True)
    result["sylow_partition_checks"] = sylow_census()

    print("GAP: W_n invariants ...", flush=True)
    result["sylow_gap_invariants"] = parse_w(run_gap(GAP_W, timeout=180))

    print("GAP: named p-automata level quotients ...", flush=True)
    result["named_p_automata_levels"] = parse_named(
        run_gap(GAP_NAMED, timeout=300))

    print("GAP: transitive p-groups ...", flush=True)
    trans_out = run_gap(GAP_TRANSITIVE, timeout=300)
    heads, records = parse_transitive(trans_out)
    result["transitive_pgroup_summary"] = summarize_transitive(heads, records)
    # Keep full records for degrees 8 and 9 (26 + 5); for degree 16 keep
    # a compact summary only (1001 records are summarised above).
    result["transitive_pgroup_records_small"] = [
        r for r in records if r["degree"] in (8, 9)]
    result["transitive_pgroup_records_degree16_count"] = sum(
        1 for r in records if r["degree"] == 16)

    print("GAP: regular Heisenberg and small p-group census ...", flush=True)
    reg27, sg128_134, small = parse_tiny(run_gap(GAP_TINY, timeout=240))
    result["regular_heisenberg_27"] = reg27
    result["smallgroup_128_134"] = sg128_134
    result["small_pgroup_census"] = small

    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)
    # compact console summary
    print(json.dumps({
        "sylow_checks": [
            (r["p"], r["n"], r["tau_enum"], r["poly_partition_count"],
             r["tau_equals_partitions"])
            for r in result["sylow_partition_checks"]],
        "named_levels": [
            (r["group"], r["level"], r["order_log_p"],
             r["exponent_log_p"], r["derived_length"],
             r["cycle_types_full"], r["regular_action_tau"])
            for r in result["named_p_automata_levels"]],
        "transitive_summary": [
            {k: v for k, v in s.items() if k != "pgroup_total"}
            for s in result["transitive_pgroup_summary"]],
        "regular_heisenberg_27": result["regular_heisenberg_27"],
        "small_census": result["small_pgroup_census"],
    }, indent=1))


if __name__ == "__main__":
    main()
