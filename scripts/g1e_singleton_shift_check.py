#!/usr/bin/env python3
"""G1e: analytic singleton-support theorem checks.

Verifies for the {I,R,S} dihedral template with singleton T={t}:
- the general cycle-type parameters (delta_k,r_k) of P_k=S R^k (k=0..7)
  are pairwise distinct for odd primes m>=13;
- explicit witness words R^k (1..8), S R^k (0..7), W_1,W_2, identity give
  >=17 distinct (root P-class, depth-3 cycle-type) pairs for m=13 and
  >=8+8+1=17 for m>=17.
Output: output/g1e_singleton_shift_check.json
"""
import json,os,sys,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g

def comp(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    q=[0]*len(a)
    for i,j in enumerate(a): q[j]=i
    return tuple(q)

def params_sr(m,t,kmax=7):
    eps=[1 if i==t else 0 for i in range(m)]
    inv2=(m+1)//2; res=[]; N=[0]*m
    for k in range(kmax+1):
        if k>0:
            for a in range(m): N[a]+=eps[(a+k-1)%m]
        astar=(-k*inv2)%m
        delta=1 if N[astar]>0 else 0
        seen=[0]*m; r=0
        for a in range(m):
            if a==astar or seen[a]: continue
            b=(-a-k)%m; seen[a]=seen[b]=1
            if N[a]+N[b]>0: r+=1
        res.append([delta,r])
    return res

def witness_pairs(m,t):
    trans,outs=g.template(m,{t})
    pl=g.automata_c.level_perms(m,3,trans,outs,3)
    R=tuple(int(x) for x in pl[1]); S=tuple(int(x) for x in pl[2]); I=tuple(range(m**3))
    pairs=set(); Rpow=[I]
    for k in range(1,9):
        Rpow.append(comp(R,Rpow[-1]))
        pairs.add((g.pclass(g.root_perm(Rpow[-1],m),m), g.cyc_type(Rpow[-1])))
    for k in range(8):
        p=comp(S,Rpow[k]); pairs.add((g.pclass(g.root_perm(p,m),m), g.cyc_type(p)))
    for k in (1,2):
        p=comp(S,Rpow[k]); W=comp(p,p)
        pairs.add((g.pclass(g.root_perm(W,m),m), g.cyc_type(W)))
    pairs.add((g.pclass(g.root_perm(I,m),m), g.cyc_type(I)))
    return len(pairs)

def main():
    out=[]
    for m in [13,17,19]:
        all_ok=True; minpairs=999; badseq=[]
        for t in range(m):
            vals=params_sr(m,t)
            if len(set(map(tuple,vals)))<8:
                all_ok=False; badseq.append((t,vals))
            w=witness_pairs(m,t)
            minpairs=min(minpairs,w)
            if w<17: badseq.append(('witness',t,w))
        rec={'m':m,'all_singleton_SR_params_distinct':all_ok,'min_witness_pairs':minpairs,'bad':badseq[:3]}
        out.append(rec); print(rec,flush=True)
    for m in [23,29,31,37]:
        # sample shifts including center and near points
        pts=sorted(set([0,1,2,3,m//2,(m-1)//2]+[m-1,m-2]))
        vals=[]
        for t in pts:
            vals.append({'t':t,'params_distinct':len(set(map(tuple,params_sr(m,t))))==8})
        rec={'m':m,'sampled_shifts':vals,'all_sampled_distinct':all(v['params_distinct'] for v in vals)}
        out.append(rec); print(rec,flush=True)
    with open(os.path.join(ROOT,'output','g1e_singleton_shift_check.json'),'w') as f:
        json.dump(out,f,indent=1)
if __name__=='__main__': main()
