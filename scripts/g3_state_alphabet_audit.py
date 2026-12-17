#!/usr/bin/env python3
"""G3 audit: root conjugacy classes of states, g3, cube/weyl/Twin-orbit
summary and quotient/root screening on the 120 exact rerank cores.
"""
import json, math, os, sys
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import independent_revalidate_round3 as ir

def compose(a,b):
    return tuple(a[b[i]] for i in range(len(a)))

def inv_perm(p):
    q=[0]*len(p)
    for i,j in enumerate(p): q[j]=i
    return tuple(q)

def group_closure(gens, cap=200000):
    ident=tuple(range(len(gens[0])))
    seen={ident}; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for s in gens:
                h=compose(s,g)
                if h not in seen:
                    seen.add(h); nxt.append(h)
                    if len(seen)>cap: return seen, False
        frontier=nxt
    return seen, True

def conjugacy_classes(elems):
    elems=list(elems); idx={x:i for i,x in enumerate(elems)}
    parent=list(range(len(elems)))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: parent[rb]=ra
    for gi,g in enumerate(elems):
        for h in elems:
            # conjugate by h
            conj=compose(compose(h,g),inv_perm(h))
            union(gi, idx[conj])
    groups=defaultdict(list)
    for i,x in enumerate(elems): groups[find(i)].append(x)
    cid={}
    for k,(r,lst) in enumerate(groups.items()):
        for x in lst: cid[x]=k
    return cid, len(groups)

def root_stats(trans,out,A):
    S=len(out)
    root_perms=[tuple(r) for r in out]
    P,ok=group_closure(root_perms)
    cid,ncl=conjugacy_classes(P)
    root_classes=Counter(cid[p] for p in root_perms)
    n_ident=sum(1 for p in root_perms if p==tuple(range(A)))
    n_dup=len(root_perms)-len(set(root_perms))
    # B8(P) BFS over roots + inverses
    ident=tuple(range(A))
    gens=[]
    seen_g=set()
    for p in root_perms:
        for x in (p,inv_perm(p)):
            if x not in seen_g: seen_g.add(x); gens.append(x)
    ball={ident}; frontier=[ident]
    for r in range(1,9):
        nxt=[]
        for g in frontier:
            for s in gens:
                h=compose(s,g)
                if h not in ball: ball.add(h); nxt.append(h)
        frontier=nxt
    classes_met={cid[x] for x in ball if x in cid}
    orders=[1]
    # generated element max order
    return {
        "P_order": len(P), "P_closure_ok": ok,
        "root_classes_of_states": len(root_classes),
        "root_class_max_multiplicity": max(root_classes.values()) if root_classes else 0,
        "root_dup_count": n_dup, "root_identity_count": n_ident,
        "B8P_size": len(ball), "E_P_B8P": len(classes_met),
        "B8P_capped_group": len(P) if ok else None,
    }

def active_level3_states(trans,out,A):
    perms=[]
    for s in range(len(trans)):
        p=ir.level_perm(trans,out,s,3,A)
        if p != tuple(range(A**3)):
            perms.append(p)
    distinct=set(perms)
    return len(distinct)

def main():
    rr=json.load(open(os.path.join(ROOT,"output","exact_class_rerank_results.json")))
    rows=rr["ranked_unsaturated_exact_l3"]
    recs=[]
    dist=Counter()
    for row in rows:
        A=row["A"]; trans=row["core_trans"]; out=row["core_out"]
        try:
            g3=active_level3_states(trans,out,A)
            rs=root_stats(trans,out,A)
        except Exception as e:
            recs.append({"core_id":row["core_id"],"error":str(e)}); continue
        rec={
          "core_id":row["core_id"],"A":A,"reduced_states":row.get("reduced_states"),
          "k1_nontrivial":row.get("k1_nontrivial"),"g3_computed":g3,
          "E_cl_B8":row.get("l3_classes_met_ball"),"l3_order":row.get("l3_order"),
          "l3_ball":row.get("l3_ball"),"proxy_stage1":row.get("proxy_stage1"),
          **rs
        }
        recs.append(rec)
        dist[(A,g3,rs["root_classes_of_states"])]+=1
    # summaries
    g3dist=Counter(r.get("g3_computed") for r in recs if "g3_computed" in r)
    A_g3=Counter((r.get("A"),r.get("g3_computed")) for r in recs if "g3_computed" in r)
    rc_dist=Counter(r.get("root_classes_of_states") for r in recs if "root_classes_of_states" in r)
    dup_cases=[r for r in recs if r.get("root_dup_count",0)>0 or r.get("root_identity_count",0)>0]
    large_g3=[r for r in recs if r.get("g3_computed",0)>=4]
    max_state_class_mult=max((r.get("root_class_max_multiplicity",0) for r in recs), default=0)
    out={
      "n":len(recs),
      "g3_distribution":dict(g3dist),
      "A_g3_distribution":{f"{a},{g}":c for (a,g),c in sorted(A_g3.items())},
      "root_classes_of_states_distribution":dict(rc_dist),
      "dup_or_identity_root_cases":[{"core_id":r["core_id"],"A":r["A"],"S":r["reduced_states"],"root_dup":r["root_dup_count"],"root_id":r["root_identity_count"],"E_cl":r["E_cl_B8"]} for r in dup_cases],
      "g3_ge4_cases":large_g3,
      "max_root_class_multiplicity":max_state_class_mult,
      "records":recs,
    }
    path=os.path.join(ROOT,"output","g3_state_alphabet_audit.json")
    json.dump(out,open(path,"w"),indent=1)
    print(json.dumps({k:out[k] for k in out if k not in ("records",)},indent=1)[:6000])

if __name__=="__main__": main()
