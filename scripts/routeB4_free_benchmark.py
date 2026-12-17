#!/usr/bin/env python3
"""Free-group conjugacy-ball benchmark for Route B4.

Enumerates reduced words in F_2 (symmetric rank-2 generating set, 4 letters,
inverse pairs 0<->2, 1<->3) up to radius R and groups them by free conjugacy
class (cyclically reduced cyclic word).  Compares exact inverse-fiber
expectation and poly-fiber mass with the alternating tower invariants.

Writes output/routeB4_free_benchmark.json.
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INV = {0:2, 2:0, 1:3, 3:1}

def reduce_word(w):
    st=[]
    for x in w:
        if st and INV[st[-1]]==x: st.pop()
        else: st.append(x)
    return tuple(st)

def cyclic_canonical(w):
    # w is reduced; cyclically reduce then canonical rotation including inverses? Conjugacy class represented by cyclic word up to rotation only (not inverse unless conjugate? in free group g^-1 not conjugate generally).
    w=list(w)
    while len(w)>=2 and INV[w[0]]==w[-1]:
        w=w[1:-1]
    if not w: return ()
    # canonical minimal rotation
    n=len(w)
    rots=[tuple(w[i:]+w[:i]) for i in range(n)]
    return min(rots)

def main():
    Rmax=10
    # enumerate reduced words by length, store words? use tuples small
    words=[()]
    cur=[()]
    allw=[()]
    shells={0:1}
    for L in range(1,Rmax+1):
        nxt=[]
        for w in cur:
            for x in range(4):
                if w and INV[w[-1]]==x: continue
                nw=w+(x,); nxt.append(nw); allw.append(nw)
        shells[L]=len(nxt); cur=nxt
    rows=[]
    # group by class for radius cutoff: note class canonical for each word
    canon={w: cyclic_canonical(w) for w in allw}
    for R in range(0,Rmax+1):
        wordsR=[w for w in allw if len(w)<=R]
        cnt=Counter(canon[w] for w in wordsR)
        fibers=list(cnt.values()); B=len(wordsR)
        maxfib=max(fibers)
        # poly-fiber mass threshold 4R (same diagnostic as tower)
        P=max(1,4*R)
        mass=sum(c for c in fibers if c<=P)/B
        # theoretical free bound threshold C * R * 3^{log_3(R^2)} not needed
        rows.append(dict(R=R, ball=B, classes=len(cnt), expectation=len(cnt)/B,
                         max_fiber=maxfib, mean_fiber=B/len(cnt),
                         max_fiber_rate=(maxfib**(1/R) if R>0 else 1),
                         fiber_hist_top=sorted(fibers,reverse=True)[:10],
                         mass_le_4R=mass,
                         mass_le_2R=sum(c for c in fibers if c<=max(1,2*R))/B,
                         mass_le_R=sum(c for c in fibers if c<=max(1,R))/B))
    out=dict(source="routeB4_free_benchmark", rank=2, shells=shells, rows=rows)
    p=ROOT/"output/routeB4_free_benchmark.json"
    p.write_text(json.dumps(out,indent=1)+"\n")
    print(json.dumps(rows,indent=1))

if __name__=="__main__": main()
