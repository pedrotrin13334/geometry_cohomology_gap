#!/usr/bin/env python3
"""Random twin-orbit compression checks for P=C3 acting on two 3-orbits."""
import json, os, random
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def compose(a,b):
    return tuple(a[b[i]] for i in range(len(a)))

def level_perm(trans,out,s,m,A):
    n=A**m; p=[]
    for idx in range(n):
        x=idx; digits=[]
        for _ in range(m): digits.append(x%A); x//=A
        digits.reverse(); q=s; img=0
        for a in digits:
            b=out[q][a]; img=img*A+b; q=trans[q][a]
        p.append(img)
    return tuple(p)

def group_order(trans,out,m,A,cap=200000):
    S=len(trans)
    gens=[level_perm(trans,out,s,m,A) for s in range(S)]
    ident=tuple(range(A**m)); seen={ident}; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for s in gens:
                h=compose(s,g)
                if h not in seen:
                    seen.add(h); nxt.append(h)
                    if len(seen)>cap: return None
        frontier=nxt
    return len(seen)

def delete_orbit(trans,out,A,keep):
    old_to_new={a:i for i,a in enumerate(keep)}
    new_out=[[old_to_new[out[s][a]] for a in keep] for s in range(len(trans))]
    new_trans=[[trans[s][a] for a in keep] for s in range(len(trans))]
    return new_trans,new_out

def main():
    random.seed(20261217)
    res=[]
    for t in range(8):
        A=6; S=2
        # C3 rotation simultaneously on two 3-orbits {0,1,2} and {3,4,5}
        rot=[(i%3+1)%3 + 3*(i//3) for i in range(A)]
        out=[rot, list(range(A))]
        # twin columns: columns on 3,4,5 equal those on 0,1,2 respectively
        cols=[random.randrange(S) for _ in range(3)]
        trans=[[0]*A for _ in range(S)]
        for a in range(A):
            c=cols[a%3]
            # state-specific columns: state0=c, state1=cols[(a+1)%3] but twin-shifted
            trans[0][a]=c
            trans[1][a]=cols[(a+1)%3]
        keep=[0,1,2]
        t2,o2=delete_orbit(trans,out,A,keep)
        before={m:group_order(trans,out,m,A,cap=150000) for m in (2,3)}
        after={m:group_order(t2,o2,m,3,cap=150000) for m in (2,3)}
        res.append({'case':t,'cols':cols,'order_before':before,'order_after':after,
                    'match_level2':before[2]==after[2],
                    'match_level3':before[3]==after[3],
                    'both_capped':before[2] is None and after[2] is None})
    ok=all(r['match_level2'] and (r['match_level3'] or r['both_capped']) for r in res)
    out={'records':res,'all_match':ok}
    path=os.path.join(ROOT,'output','g3b_twin_orbit_check.json')
    json.dump(out,open(path,'w'),indent=1)
    print('all_match',ok)
    for r in res: print(r['case'],r['cols'],r['order_before'],r['order_after'])

if __name__=='__main__': main()
