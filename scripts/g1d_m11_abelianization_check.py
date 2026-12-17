#!/usr/bin/env python3
"""m=11 low cycle-type LB cases: test R-exponent mod121 / S-parity tuple.
Checks (i) B8 class-function-augmented tuple counts, (ii) consistency of the
exponent assignment through radius 12 (no conflicting values for same perm).
The exponent map is a homomorphism if well-defined globally; GAP gives
AbelianInvariants(G3)=[2,121] for the complement missing0 case.
Output: output/g1d_m11_abelianization_check.json
"""
import json,os,sys,collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g

def check(m,T):
    trans,outs=g.template(m,T)
    pl=g.automata_c.level_perms(m,3,trans,outs,3)
    perms=[tuple(int(x) for x in p) for p in pl]
    gens=[]; inc=[]
    for idx,nm in [(1,'R'),(2,'S')]:
        gm=perms[idx]; gi=g.inv_perm_tuple(gm)
        if gm!=tuple(range(len(gm))):
            gens.append(gm); inc.append((1,0) if nm=='R' else (0,1))
            if gi!=gm:
                gens.append(gi); inc.append((-1,0) if nm=='R' else (0,-1))
    seen=set(); G=[]; II=[]
    for gm,ic in zip(gens,inc):
        if gm not in seen: seen.add(gm); G.append(gm); II.append(ic)
    ident=tuple(range(m**3)); ball={ident:(0,0)}; fr=[ident]; conflict12=0
    # B8 storage plus extend to R=12 for conflict check
    for rr in range(1,13):
        nxt=[]
        for x in fr:
            eh,es=ball[x]
            for gm,(dh,ds) in zip(G,II):
                y=g.compose_tuple(gm,x); val=((eh+dh)%121,(es+ds)%2)
                if y in ball:
                    if rr<=8 and False: pass
                    if ball[y]!=val and rr>8: conflict12+=1
                    if ball[y]!=val and rr<=8: conflict12+=1
                else:
                    ball[y]=val; nxt.append(y)
        fr=nxt
        if rr==8: ball8=dict(ball)
    pairs=set(); tuples=set(); tuples_map=set()
    for p,(eh,es) in ball8.items():
        pc=g.pclass(g.root_perm(p,m),m); ct=tuple(sorted(collections.Counter(g.cyc_type(p)).items()))
        pairs.add((pc,ct)); tuples.add((pc,ct,eh,es)); tuples_map.add((pc,ct,str(pc),eh,es))
    return {'T_size':len(T),'T':sorted(T),'B8':len(ball8),
            'cycle_type_Pclass_LB':len(pairs),
            'expTuple_count':len(tuples),
            'conflict12':conflict12}

def main():
    out=[]
    # original low patterns
    orig=json.load(open(os.path.join(ROOT,'output','g1_sparse_orbit_splitting_check.json')))
    for r0 in orig:
        if r0['m']==11 and r0.get('cycle_type_Pclass_LB',99)<17:
            rec=check(11,set(r0['T_R'])); rec['pattern']=r0['pattern']; out.append(rec)
            print(rec,flush=True)
    # all cosingleton shifts with LB16/15
    for t in range(11):
        rec=check(11,set(range(11))-{t}); rec['pattern']=f'cosingleton_missing_{t}'; out.append(rec)
        print(rec,flush=True)
    with open(os.path.join(ROOT,'output','g1d_m11_abelianization_check.json'),'w') as f:
        json.dump(out,f,indent=1)
if __name__=='__main__': main()
