#!/usr/bin/env python3
"""Random check of Lemma 31 twin-orbit compression (C2, A=4 or 6,
state roots in {id, global pair-swap}), verifying level-2 group order
before/after deleting a twin P-orbit."""
import json, os, random, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"scripts"))
import twin_orbit_compression_check as toc

def make_case(r, S, seed):
    rng=random.Random(seed)
    A=2*r
    swap=[a^1 for a in range(A)]
    ident=list(range(A))
    out=[]
    for s in range(S):
        out.append(swap if rng.random()<0.5 and s>0 else ident)
    trans=[[rng.randrange(S) for _ in range(A)] for _ in range(S)]
    # make last pair twin of previous pair (same column at corresponding letters)
    for s in range(S):
        for b in (0,1):
            trans[s][2*(r-1)+b]=trans[s][2*(r-2)+b]
    return trans,out,A

def main():
    cases=[]
    for seed in range(12):
        r=3 if seed%2==0 else 2
        A=2*r; S=2 if seed%3 else 3
        trans,out,A=make_case(r,S,seed)
        ob={m: toc.group_order(trans,out,m,A,cap=120000) for m in (2,3)}
        keep=list(range(A-2)); old_to_new={a:i for i,a in enumerate(keep)}
        t2,o2=toc.delete_orbit(trans,out,A,keep,old_to_new)
        na={m: toc.group_order(t2,o2,m,len(keep),cap=120000) for m in (2,3)}
        cases.append({
          "seed":seed,"A":A,"S":S,"A_after":len(keep),
          "order_before":ob,"order_after":na,
          "match_level2": ob[2]==na[2] and ob[2] is not None,
          "match_level3": ob[3]==na[3] and ob[3] is not None,
        })
    summary={
      "n":len(cases),
      "level2_match_count":sum(1 for c in cases if c["match_level2"]),
      "level3_match_count":sum(1 for c in cases if c["match_level3"]),
      "all_level2_matched":all(c["match_level2"] for c in cases),
      "cases":cases,
    }
    json.dump(summary,open(os.path.join(ROOT,"output","g3_twin_orbit_random_check.json"),"w"),indent=1)
    print(json.dumps({k:v for k,v in summary.items() if k!="cases"},indent=1))
if __name__=="__main__": main()
