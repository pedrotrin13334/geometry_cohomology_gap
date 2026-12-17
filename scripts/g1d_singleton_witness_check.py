#!/usr/bin/env python3
"""Verify the analytic singleton T={0} witness set (Lemmas G1d-A/B/C)
for odd primes m=11..37. Checks cycle-type formulas and >=17 distinct
(P-class, cycle-type) pairs, without BFS (only explicit short words).
Output: output/g1d_singleton_witness_check.json
"""
import json,os,sys,collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g
def comp(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    q=[0]*len(a)
    for i,j in enumerate(a): q[j]=i
    return tuple(q)
def profile(p):
    return tuple(sorted(collections.Counter(g.cyc_type(p)).items()))
def expected_SR(m,k):
    if k==0:
        return ((1,m*m),(2,m*m*(m-1)//2))
    if k%2==1:
        j=(k+1)//2
        return tuple(sorted([(1,m*m),(2*m*m,j),(2,m*m*((m-1)//2-j))]))
    j=k//2
    return tuple(sorted([(2*m*m,j),(m*m,1),(2,m*m*((m-1)//2-j))]))
def expected_W(m,k):
    return tuple(sorted([(1,m*m*(m-k-1)),(m*m,k+1)]))
res=[]
for m in [11,13,17,19,23,29,31,37]:
    T={0}
    trans,outs=g.template(m,T)
    pl=g.automata_c.level_perms(m,3,trans,outs,3)
    R=tuple(int(x) for x in pl[1]); S=tuple(int(x) for x in pl[2]); I=tuple(range(len(R)))
    Ri=inv(R)
    pairs={}; formulas_ok=True; distinct_refl=True; distinct_W=True; big_cycles=True
    # R^k k=1..8: single m^3-cycle
    cur=I
    for k in range(1,9):
        cur=comp(R,cur); pr=profile(cur)
        if pr!=((m**3,1),): big_cycles=False
        pairs[(g.pclass(g.root_perm(cur,m),m),pr)]=f'R^{k}'
    # S R^k k=0..7
    refl_profs=set()
    cur=I
    for k in range(8):
        if k>0: cur=comp(R,cur)
        p=comp(S,cur); pr=profile(p); refl_profs.add(pr)
        if pr!=expected_SR(m,k): formulas_ok=False
        pairs[(g.pclass(g.root_perm(p,m),m),pr)]=f'SR^{k}'
    # W_k k=1..3
    W_profs=set()
    for k in range(1,4):
        Rk=I
        for _ in range(k): Rk=comp(R,Rk)
        w=comp(S,comp(Rk,comp(S,Rk)))
        pr=profile(w); W_profs.add(pr)
        if pr!=expected_W(m,k): formulas_ok=False
        if g.root_perm(w,m)!=(0,)*m: pass
        pairs[(g.pclass(g.root_perm(w,m),m),pr)]=f'W{k}'
    # identity element itself
    pairs[(('id',),profile(I))]='id'
    if len(refl_profs)!=8: distinct_refl=False
    if len(W_profs)!=3: distinct_W=False
    res.append({'m':m,'pairs':len(pairs),'ge17':len(pairs)>=17,
                'big_cycles_ok':big_cycles,'SR_formulas_ok':formulas_ok,
                'refl_distinct_8':distinct_refl,'W_formulas_ok':formulas_ok,
                'W_distinct_3':distinct_W,
                'pair_labels':sorted(pairs.values())})
    print(res[-1],flush=True)
with open(os.path.join(ROOT,'output','g1d_singleton_witness_check.json'),'w') as f:
    json.dump(res,f,indent=1)
