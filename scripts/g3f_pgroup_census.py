#!/usr/bin/env python3
"""G3f computational census for G3e-O8: small p-group level-quotient
families under Corollary G3-E.

Scans with GAP SmallGroups:
 (1) p=3, order 729 (all 504 groups), canonical MinimalGeneratingSet,
     ball radius 8 capped at 365 (= floor((729-1)/2)); records groups
     with |B8|>=122, saturation<1/2 possible, and ratio |B8|/|B7|>3/2;
     computes exact E_cl for any ratio hit.
 (2) p=2, order 256, all groups with d(G)<=4, canonical
     MinimalGeneratingSet, ball capped at 128 (saturation<1/2 requires
     |B8|<128); records |B8| in [122,127] and ratio |B8|/|B7|>3/2, and
     exact E_cl for any ratio hit.

Scope/audit: one canonical minimal generating set per group.  If a
group has another minimal generating set with different ball data this
census does not see it; the analytic lemmas (d=4 elimination etc.) are
independent of this scope.  Labelled COMPUTATIONAL.
"""
import json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COMMON = r'''
BallCapped := function(G, gens, R, cap)
  local sym, seen, front, nxt, r, x, g, y, sizes;
  sym := [];
  for g in gens do
    if not g in sym then Add(sym,g); fi;
    if not g^-1 in sym then Add(sym,g^-1); fi;
  od;
  seen := [One(G)]; front := [One(G)]; sizes := [1];
  for r in [1..R] do
    nxt := [];
    for x in front do
      for g in sym do
        y := x*g;
        if not y in seen then Add(seen,y); Add(nxt,y); fi;
      od;
    od;
    front := nxt; Add(sizes, Length(seen));
    if Length(seen) >= cap then return [1, Length(seen), sizes, []]; fi;
  od;
  return [0, Length(seen), sizes, seen];
end;;
ExactECl := function(G, B)
  local CC, hits;
  CC := ConjugacyClasses(G);
  hits := Filtered(CC, c -> not Intersection(c, B) = []);
  return Length(hits);
end;;
'''


def run_gap(code, timeout=580):
    p = subprocess.run(["gap", "-q", "-b"], input=code,
                       capture_output=True, text=True, timeout=timeout)
    return p.stdout, p.stderr


def parse_hits(out):
    hits = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("RATIOHIT"):
            parts = line.split()
            rec = {}
            for tok in parts[1:]:
                if "=" in tok:
                    k, v = tok.split("=", 1)
                    rec[k] = v
            hits.append(rec)
    return hits


def scan_729():
    code = COMMON + r'''
t0 := Runtime();;
nwin := 0;; nratio := 0;;
for i in [1..504] do
  G := SmallGroup(729, i);
  mg := MinimalGeneratingSet(G);
  if mg = fail or Length(mg) = 0 then mg := SmallGeneratingSet(G); fi;
  st := BallCapped(G, mg, 8, 365);
  if st[1] = 0 and st[2] >= 122 then
    nwin := nwin+1;
    if st[3][9]*2 > 3*st[3][8] then
      nratio := nratio+1;
      Print("RATIOHIT i=", i, " d=", Length(mg), " B8=", st[2],
            " B7=", st[3][8], " sizes=", st[3], "\n");
      Print("   E_cl=", ExactECl(G, st[4]), "\n");
    fi;
  fi;
od;
Print("SUMMARY_729 ms=", Runtime()-t0, " win122_364=", nwin, " ratiohits=", nratio, "\n");
QUIT;
'''
    out, err = run_gap(code, timeout=120)
    return {"total_groups": 504, "ratio_hits": parse_hits(out),
            "summary_line": [l for l in out.splitlines() if "SUMMARY_729" in l],
            "source": "GAP SmallGroups order 729 canonical minimal generating set; cap 365"}


def scan_256():
    code = COMMON + r'''
t0 := Runtime();;
nd := 0;;
nwin := 0;; nratio := 0;;
for i in [1..56092] do
  G := SmallGroup(256, i);
  mg := MinimalGeneratingSet(G);
  if mg = fail or Length(mg) = 0 then mg := SmallGeneratingSet(G); fi;
  if Length(mg) <= 4 then
    nd := nd+1;
    st := BallCapped(G, mg, 8, 128);
    if st[1] = 0 and st[2] >= 122 then
      nwin := nwin+1;
      if st[3][9]*2 > 3*st[3][8] then
        nratio := nratio+1;
        Print("RATIOHIT i=", i, " d=", Length(mg), " B8=", st[2],
              " B7=", st[3][8], " sizes=", st[3], "\n");
        Print("   E_cl=", ExactECl(G, st[4]), "\n");
      fi;
    fi;
  fi;
od;
Print("SUMMARY_256 ms=", Runtime()-t0, " d_le4=", nd, " win122_127=", nwin,
      " ratiohits=", nratio, "\n");
QUIT;
'''
    out, err = run_gap(code, timeout=580)
    return {"total_groups": 56092, "d_le4_scanned_note":
            "see summary_line", "ratio_hits": parse_hits(out),
            "summary_line": [l for l in out.splitlines() if "SUMMARY_256" in l],
            "source": "GAP SmallGroups order 256 canonical minimal generating set; d<=4; cap 128"}


def main():
    res = {
        "script": "scripts/g3f_pgroup_census.py",
        "scan_729_minimal_gen": scan_729(),
        "scan_256_d_le4_minimal_gen": scan_256(),
    }
    outp = os.path.join(ROOT, "output", "g3f_pgroup_census.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    print(res["scan_729_minimal_gen"]["summary_line"],
          "hits", res["scan_729_minimal_gen"]["ratio_hits"])
    print(res["scan_256_d_le4_minimal_gen"]["summary_line"],
          "hits", res["scan_256_d_le4_minimal_gen"]["ratio_hits"])


if __name__ == "__main__":
    main()
