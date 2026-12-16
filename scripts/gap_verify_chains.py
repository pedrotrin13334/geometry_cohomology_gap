#!/usr/bin/env python3
"""Bounded GAP verification of maximal subgroup chains (Axis 2 audit).

For feasible finite level quotients of the automaton-datum records with
non-prime-power order (and a small sample of p-group levels), reconstruct
the level group in GAP, call MaximalSubgroups, take a normal-maximal chain
(quotient groups defined) and an arbitrary alternative chain, and record
chain length, factor orders, and non-uniqueness diagnostics.

Writes data/gap_maximal_chains.json.  The main numeric k2 values in
profiles_3axis.csv use the exact normal-maximal-chain formula; this script
validates it by GAP on every task within ORDER_BOUND and records all rows
above the bound as TIMEOUT/bound_exceeded (never silently dropped).
"""
import ast
import json
import os
import sqlite3
import subprocess
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "data", "gap_maximal_chains.json")
GAP_SCRIPT = os.path.join(ROOT, "data", "generated_gap_chains.g")
GAP_RAW = os.path.join(ROOT, "data", "gap_maximal_chains_raw.tsv")
ORDER_BOUND = 5000
GAP_TIMEOUT = 240

AUTO_JSON = {
    "automata3": os.path.join(ROOT, "results", "atlas", "automata3_sweep.json"),
    "automata4b": os.path.join(ROOT, "results", "atlas", "automata4b_enriched.json"),
    "automata3t": os.path.join(ROOT, "results", "atlas", "automata_3_3_enriched.json"),
    "automata2t": os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json"),
}


def parse_auto_rep(v):
    tr = v["trans"]
    ou = v["outs"]
    if isinstance(tr, str):
        tr = json.loads(tr)
    if isinstance(ou, str):
        parsed = ast.literal_eval(ou)
        ou = [o if isinstance(o, str) else "(" + ",".join(map(str, o)) + ")" for o in parsed]
    else:
        ou = [str(o) for o in ou]
    return tr, ou


def gap_trans(tr):
    return "[" + ",".join("[" + ",".join(str(x) for x in row) + "]" for row in tr) + "]"


def gap_outs(ou):
    return "[" + ",".join(str(o) for o in ou) + "]"


def prime_factor_list(order_text, prime_col, exp_col):
    n = int(order_text)
    if n == 1:
        return []
    if prime_col is not None and exp_col is not None:
        return [int(prime_col)] * int(exp_col)
    fac = []
    x = n
    d = 2
    while d * d <= x:
        while x % d == 0:
            fac.append(d)
            x //= d
        d = 3 if d == 2 else d + 2
    if x > 1:
        fac.append(x)
    return fac


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    reps = {}
    for fam, path in AUTO_JSON.items():
        with open(path) as fh:
            reps[fam] = json.load(fh)["representatives"]

    tasks = []
    skipped = []
    rows = list(con.execute("""
        SELECT p.id AS pid, p.name, p.family, l.n, l.order_text, l.order_bits,
               l.prime, l.exponent, l.status
        FROM level l JOIN presentation p ON p.id = l.presentation_id
        WHERE p.family IN ('automata2t','automata3t','hanoi')
        ORDER BY p.name, l.n
    """))
    p_samples_per_family = defaultdict(int)
    seen_p_ids = set()
    for r in rows:
        n = int(r["order_text"])
        if n == 1:
            continue
        is_nonprime = r["prime"] is None
        if is_nonprime:
            if n > ORDER_BOUND:
                skipped.append({
                    "presentation_id": r["pid"], "name": r["name"], "family": r["family"],
                    "n": r["n"], "order": r["order_text"], "order_bits": r["order_bits"],
                    "status": "TIMEOUT", "reason": "order exceeds ORDER_BOUND=%d" % ORDER_BOUND,
                    "bound": "order<=%d; GAP_TIMEOUT=%ds" % (ORDER_BOUND, GAP_TIMEOUT),
                })
                continue
        else:
            key = (r["family"], r["name"])
            if key in seen_p_ids:
                continue
            if n > 1000:
                continue
            if p_samples_per_family[r["family"]] >= 12:
                continue
            seen_p_ids.add(key)
            p_samples_per_family[r["family"]] += 1
        task = {
            "presentation_id": r["pid"], "name": r["name"], "family": r["family"],
            "n": r["n"], "expected_order": n, "order_bits": r["order_bits"],
            "status": r["status"], "is_p_group": not is_nonprime,
            "prime_factorization": prime_factor_list(r["order_text"], r["prime"], r["exponent"]),
        }
        if r["family"] == "hanoi":
            task["gap_setup"] = "hanoi"
        else:
            if r["name"] not in reps[r["family"]]:
                skipped.append({**task, "status": "SKIPPED", "reason": "missing JSON representative"})
                continue
            tr, ou = parse_auto_rep(reps[r["family"]][r["name"]])
            task["trans"] = tr
            task["outs"] = ou
        tasks.append(task)

    lines = [
        'LoadPackage("fr");;',
        'LoadPackage("geometry_cohomology_gap");;',
        'outfile := "%s";;' % GAP_RAW,
        'outstream := OutputTextFile(outfile, false);;',
        'tasks := [',
    ]
    for t in tasks:
        if t.get("gap_setup") == "hanoi":
            lines.append('  rec(pid:=%d, name:="%s", fam:="hanoi", n:=%d, expected:=%d, trans:=[], outs:=[], isp:=%s),' % (
                t["presentation_id"], t["name"], t["n"], t["expected_order"],
                "true" if t["is_p_group"] else "false"))
        else:
            lines.append('  rec(pid:=%d, name:="%s", fam:="%s", n:=%d, expected:=%d, trans:=%s, outs:=%s, isp:=%s),' % (
                t["presentation_id"], t["name"], t["family"], t["n"], t["expected_order"],
                gap_trans(t["trans"]), gap_outs(t["outs"]),
                "true" if t["is_p_group"] else "false"))
    lines.append('];;')
    lines.append(r'''
nmchain := function(G, prefer_normal)
  local cur, ms, nms, pick, facs, allnorm, idx;
  cur := G; facs := []; allnorm := true;
  while Size(cur) > 1 do
    ms := MaximalSubgroups(cur);
    if prefer_normal then
      nms := Filtered(ms, m -> IsNormal(cur, m));
    else
      nms := Filtered(ms, m -> not IsNormal(cur, m));
    fi;
    if Length(nms) > 0 then pick := nms[1]; else pick := ms[1]; fi;
    idx := Index(cur, pick);
    Add(facs, idx);
    if not IsNormal(cur, pick) then allnorm := false; fi;
    cur := pick;
  od;
  return [facs, allnorm];
end;;
J := function(l) return JoinStringsWithSeparator(List(l, String), ","); end;;
for t in tasks do
  if t.fam = "hanoi" then
    G := SelfSimilarLevelQuotient(HanoiGroup(3), t.n);
  else
    gens := [];
    for s in [1..Length(t.trans)] do
      Add(gens, ActivityPerm(MealyElement(t.trans, t.outs, s), t.n));
    od;
    G := Group(gens);
  fi;
  ord := Size(G);
  ms := MaximalSubgroups(G);
  idx := List(ms, m -> Index(G, m));
  normidx := List(Filtered(ms, m -> IsNormal(G, m)), m -> Index(G, m));
  nonnorm := ForAny(ms, m -> not IsNormal(G, m));
  nres := nmchain(G, true);
  ares := nmchain(G, false);
  line := JoinStringsWithSeparator([
    "TASK", String(t.pid), t.name, t.fam, String(t.n), String(ord),
    String(Length(ms)), J(Set(idx)), J(Collected(idx)), J(Set(normidx)),
    String(nonnorm), J(nres[1]), String(nres[2]), J(ares[1]), String(ares[2])
  ], "\t");
  WriteAll(outstream, Concatenation(line, "\n"));
od;
CloseStream(outstream);
QUIT;
''')
    os.makedirs(os.path.dirname(GAP_SCRIPT), exist_ok=True)
    with open(GAP_SCRIPT, "w") as fh:
        fh.write("\n".join(lines))

    try:
        proc = subprocess.run(["gap", "-q", "-b", GAP_SCRIPT],
                              capture_output=True, text=True, timeout=GAP_TIMEOUT)
        gap_exit = proc.returncode
        gap_stderr = proc.stderr
        timed_out = False
    except subprocess.TimeoutExpired as e:
        gap_exit = -1
        gap_stderr = "GAP TIMEOUT after %ds" % GAP_TIMEOUT
        timed_out = True

    raw = ""
    if os.path.exists(GAP_RAW):
        with open(GAP_RAW) as fh:
            raw = fh.read()

    def parse_int_list(s):
        s = s.strip()
        if not s:
            return []
        return [int(x) for x in s.split(",")]

    def parse_counts(s):
        s = s.strip()
        if not s:
            return []
        out = []
        for part in s.split(","):
            part = part.strip()
            if part:
                out.append([int(part)])  # placeholder replaced below
        # GAP Collected prints [ [ 2, 3 ], [ 3, 1 ] ] -> J flattened to 2,3,3,1? Actually String(list of pairs) -> "[ [ 2, 3 ], [ 3, 1 ] ]"
        return s

    checks = []
    for line in raw.splitlines():
        if not line.startswith("TASK\t"):
            continue
        parts = line.split("\t")
        if len(parts) < 15:
            checks.append({"parse_error": "short line", "raw": line[:500]})
            continue
        # Note: GAP String of Collected(list) goes through J with String(each pair),
        # which keeps brackets and commas inside J's comma separator; parse count
        # field by balancing brackets rather than assuming tab-safe.
        try:
            # Re-split robustly: first 7 fields fixed, last have bracketed lists
            # fields: TASK(0) pid1 name2 fam3 n4 ord5 lenms6 idx7 counts8 normidx9 nonnorm10 nfac11 nallnorm12 afac13 aallnorm14
            # Since J of Collected includes no tabs, split("\t") still gives 15 fields.
            rec = {
                "presentation_id": int(parts[1]),
                "name": parts[2],
                "family": parts[3],
                "n": int(parts[4]),
                "order_gap": int(parts[5]),
                "maximal_subgroup_count": int(parts[6]),
                "maximal_indices_set": parse_int_list(parts[7]),
                "maximal_indices_counts_raw": parts[8].strip(),
                "normal_indices_set": parse_int_list(parts[9]),
                "has_nonnormal_maximal": parts[10].strip() == "true",
                "normal_chain_factors": parse_int_list(parts[11]),
                "normal_chain_all_normal": parts[12].strip() == "true",
                "alt_chain_factors": parse_int_list(parts[13]),
                "alt_chain_all_normal": parts[14].strip() == "true",
            }
        except Exception as exc:
            checks.append({"parse_error": str(exc), "raw": line[:500]})
            continue
        task_by_key = {(t["presentation_id"], t["n"]): t for t in tasks}
        t = task_by_key.get((rec["presentation_id"], rec["n"]), {})
        pf = sorted(t.get("prime_factorization", []))
        nf = sorted(rec["normal_chain_factors"])
        rec.update({
            "expected_order": t.get("expected_order"),
            "is_p_group": t.get("is_p_group"),
            "prime_factorization": pf,
            "order_matches": rec["order_gap"] == t.get("expected_order"),
            "normal_chain_matches_prime_factorization": nf == pf,
            "normal_chain_length": len(rec["normal_chain_factors"]),
            "omega_order": len(pf),
            "alt_chain_length": len(rec["alt_chain_factors"]),
            "chain_nonunique": rec["alt_chain_factors"] != rec["normal_chain_factors"],
            "k2_theta_independent_verified": nf == pf and rec["normal_chain_all_normal"],
        })
        checks.append(rec)

    out = {
        "order_bound": ORDER_BOUND,
        "gap_timeout": GAP_TIMEOUT,
        "gap_exit": gap_exit,
        "gap_timed_out": timed_out,
        "task_count": len(tasks),
        "parsed_count": len(checks),
        "skipped_or_timeout": skipped,
        "checks": checks,
        "gap_stderr_tail": gap_stderr[-2000:],
    }
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    ok = sum(1 for c in checks if c.get("normal_chain_matches_prime_factorization"))
    nonuniq = sum(1 for c in checks if c.get("chain_nonunique"))
    print("gap_verify_chains: tasks=%d parsed=%d verified_prime_factor_chain=%d nonunique_chains=%d skipped_timeout=%d gap_exit=%s timed_out=%s" % (
        len(tasks), len(checks), ok, nonuniq, len(skipped), gap_exit, timed_out))


if __name__ == "__main__":
    main()
