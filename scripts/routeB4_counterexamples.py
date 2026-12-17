#!/usr/bin/env python3
"""Route B4 exact algebraic counterexamples and audits.

1. Finite semidirect groups H=K semidirect C_q with K=(F_2)^d and fixed-point-
   free T of order q.  For g=t, the RB14 residual-loss r_t=|K| while on the
   radius-1 ball the point-fiber multiplicity N is tiny; exact ball class
   fibers are compared with the RB18 and RB15/RB23 upper bounds.
2. Abstract class-partition tree showing product of per-step maxima can be
   K^2 while the exact global lift maximum is K.
3. Sparse-level combinatorial sequence showing superlog level spacing yields
   only subexponential diagonal growth.

Writes output/routeB4_counterexamples.json.
"""
from __future__ import annotations
import json
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def mat_mul(A,B,d):
    # A,B list of row bitmasks? use columns maps int->int linear maps, represent as tuple images of basis
    out=[]
    for j in range(d):
        # image of e_j under B is B[j], then apply A
        v=B[j]; w=0
        for i in range(d):
            if (v>>i)&1: w ^= A[i]
        out.append(w)
    return tuple(out)

def mat_apply(A,v,d):
    w=0
    for i in range(d):
        if (v>>i)&1: w ^= A[i]
    return w

def mat_id(d): return tuple(1<<i for i in range(d))

def mat_pow(A,e,d):
    R=mat_id(d); B=A
    while e:
        if e&1: R=mat_mul(R,B,d)
        B=mat_mul(B,B,d); e//=2
    return R

def build_T(d):
    if d==2:
        # multiplication by x mod x^2+x+1: e1->e2, e2->e1+e2
        T=(1<<1, (1<<0)|(1<<1))  # columns images of e0,e1? check order below
        # using tuple images A[i] for input bit i
        # Want T(e0)=e1 = 2, T(e1)=e0+e1 =3
        T=(2,3)
        # T^2: T(2)=3, T(3)=2^3? apply linear -> T(1)+T(2)=2+3=1 => (3,1)
        # T^3 identity
        return T,3
    if d==4:
        # x^4+x+1, mult by x: e0->e1, e1->e2, e2->e3, e3->e0+e1
        X=(2,4,8,1|2)
        T=mat_pow(X,3,4)  # order 5
        return T,5
    raise ValueError

def run_group(d,q,T):
    Ksz=1<<d
    def mul(x,y):
        v,a=x; w,b=y
        # (v,a)(w,b) = (v + T^a w, a+b)
        return (v ^ mat_apply(mat_pow(T,a,d),w,d), (a+b)%q)
    def inv(x):
        v,a=x
        # inverse (-T^{-a}v, -a)
        B=mat_pow(T,(-a)%q,d)
        return (mat_apply(B,v,d), (-a)%q)
    elems=[(v,a) for v in range(Ksz) for a in range(q)]
    ident=(0,0)
    t=(0,1%q)
    # pick k vector e0=1
    k=(1,0)
    gens=[t,inv(t),k,inv(k)]
    # ball B1 and B2
    ball={ident}
    frontier={ident}
    balls={0:{ident}}
    for R in range(1,3):
        nxt=set()
        for x in frontier:
            for g in gens:
                y=mul(x,g)
                if y not in ball:
                    ball.add(y); nxt.add(y)
        frontier=nxt; balls[R]=set(ball)
    # conjugacy classes in whole group
    def conj_class(x):
        return {mul(mul(h,x),inv(h)) for h in elems}
    stats={}
    for R,B in balls.items():
        inv_counts={}
        for x in B:
            if x not in inv_counts:
                cls=conj_class(x)
                sz=len(B & cls)
                for y in cls:
                    if y in B: inv_counts[y]=sz
        # point projection fibers to C_q
        qcnt=Counter(a for v,a in B)
        N=max(qcnt.values())
        # class fiber for t, identity, k
        Ft=inv_counts.get(t,0)
        F1=inv_counts.get(ident,0)
        # RB relation classes are singleton in quotient C_q; n over q classes
        # RB15 sum min(r_g,n(q)) for g=t uses n(1)=qcnt[1]
        nt=qcnt[1]
        stats[R]=dict(ball=len(B), max_point_fiber_N=N,
                      point_fiber_by_Q=dict(qcnt),
                      F_ball_t=Ft, F_ball_identity=F1,
                      max_ball_class_fiber=max(inv_counts.values()),
                      RB18_r_t_times_FQ=Ksz,  # F_Q(t,B)=1
                      RB15_min_rt_nt=Ft*0 + min(Ksz, nt))
    # verify T order and fixed-free
    Tid=mat_id(d)
    return dict(d=d,q=q,K_size=Ksz,group_order=Ksz*q,
                T_order_ok=(mat_pow(T,q,d)==Tid and all(mat_pow(T,a,d)!=Tid for a in range(1,q))),
                fixed_free=(all(mat_apply(T,v,d)!=v for v in range(1,Ksz))),
                r_t=Ksz, stats=stats)

def main():
    out={}
    groups=[]
    for d in (2,4):
        T,q=build_T(d)
        groups.append(run_group(d,q,T))
    out["semidirect_r_vs_N"]=groups
    out["abstract_product_vs_global"] = dict(
        tree="two bottom classes D1,D2; below D1 one intermediate with K top children; below D2 K intermediate each with 1 top child",
        Lambda1=4,Lambda2=4, product=16, global_max_top_classes_per_bottom=4,
        note="product of independent step maxima overcounts the maximal path multiplicity"
    )
    out["sparse_level_scaling"] = dict(
        levels="m_j=j^2", radius_Rj="2 m_j",
        if_radius_growth_only_at_mj="f(W_{m_j},2m_j)>=p^j=exp(O(sqrt(R_j))) only subexponential",
        positive_density="if m_j<=D j then p^j>=exp((log p/(2D)) R_j)"
    )
    p=ROOT/"output/routeB4_counterexamples.json"
    p.write_text(json.dumps(out,indent=1)+"\n")
    print(json.dumps(out,indent=1))

if __name__=="__main__": main()
