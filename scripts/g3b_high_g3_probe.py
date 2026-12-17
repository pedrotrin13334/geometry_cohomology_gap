#!/usr/bin/env python3
"""Focused probe: g3>=5 random tables with state roots constrained to a
single conjugacy class (transpositions) for A=2,S=5 and A=3,S=5."""
import itertools, json, os, sys, time, collections, random
import numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT,'scripts'))
sys.path.insert(0, os.path.join(ROOT,'results','searches','cloud_selection'))
import independent_revalidate_round3 as ir
import long_candidate_run as lcr

def g3_count(trans,out,A):
    ident=tuple(range(A**3)); ps=set()
    for s in range(len(trans)):
        p=ir.level_perm(trans,out,s,3,A)
        if p!=ident: ps.add(p)
    return len(ps)

def main():
    random.seed(20261217)
    rng=np.random.default_rng(20261217)
    res=[]
    t0=time.time()
    for A,S in [(2,5),(3,5)]:
        ident=tuple(range(A))
        perms=list(itertools.permutations(range(A)))
        # transpositions (single conjugacy class) plus identity for A=3; A=2 transposition
        choices=[]
        for p in perms:
            # cycle type
            seen=[False]*A; lens=[]
            for i in range(A):
                if not seen[i]:
                    j=i;l=0
                    while not seen[j]: seen[j]=True;j=p[j];l+=1
                    lens.append(l)
            if sorted(lens)==[1,A-1] or p==ident:
                choices.append(list(p))
        choices=list(dict.fromkeys(tuple(c) for c in choices))
        n=0
        for t in range(160):
            trans=[[random.randrange(S) for _ in range(A)] for _ in range(S)]
            out=[list(random.choice(choices)) for _ in range(S)]
            g3=g3_count(trans,out,A)
            if g3<5: continue
            n+=1
            # evaluate ball proxy at depth 3 for A=2, depth 3 for A=3 with cap 3000
            rec={'A':A,'S':S,'g3':g3,'root_conj_classes':len({tuple(p) for p in out}),
                 'trans':trans,'out':out}
            try:
                b=lcr.ball_census_np(trans,out,A,3,8,3000)
            except Exception as e:
                b={'status':'ERROR','note':str(e)}
            rec['ball']=b or {}
            ok=(b or {}).get('status')=='OK'
            beta=(b or {}).get('beta',0.0); ratio=(b or {}).get('ball_last_ratio') or 0.0
            ht=(b or {}).get('h_type',9.0)
            rec['stage1_proxy']=bool(ok and beta>0.6 and ratio>1.5 and not (b or {}).get('ball_capped'))
            rec['stage2_proxy']=bool(ok and not (b or {}).get('ball_capped') and ht<=0.35)
            res.append(rec)
    summ={
        'elapsed':round(time.time()-t0,2),
        'n_g3_ge5':len(res),
        'by_A_S':{str(k):v for k,v in collections.Counter((r['A'],r['S']) for r in res).items()},
        'g3_dist':dict(collections.Counter(r['g3'] for r in res)),
        'stage1_count':sum(1 for r in res if r['stage1_proxy']),
        'stage2_count':sum(1 for r in res if r['stage2_proxy']),
        'stage1_records':[{k:v for k,v in r.items() if k not in ('trans','out')} for r in res if r['stage1_proxy']][:10],
    }
    out={'summary':summ,'records':[{k:v for k,v in r.items() if k not in ('trans','out')} for r in res]}
    json.dump(out,open(os.path.join(ROOT,'output','g3b_high_g3_probe.json'),'w'),indent=1)
    print(json.dumps(summ,indent=1))

if __name__=='__main__': main()
