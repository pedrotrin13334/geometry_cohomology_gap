#!/usr/bin/env python3
"""G1-D extended checks: dihedral template {I,R,S} over more primes/patterns.
Uses g1_sparse_orbit_splitting_check.run_case (automata_c level3 + B8 BFS).
Output: output/g1d_sparse_orbit_check.json
"""
import json, os, sys, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g1

def main():
    recs=[]
    t0=time.time()
    # all shifted singletons and co-singletons for small primes
    for m in [11,13,17]:
        for t in range(m):
            rec=g1.run_case(m,{t}); rec.update({'pattern':f'singleton_shift_{t}','family':'singleton_shift'}); recs.append(rec)
            print('m',m,'single',t,'LB',rec.get('cycle_type_Pclass_LB'),'B8',rec.get('B8'),flush=True)
        if m<=13:
            for t in range(m):
                T=set(range(m))-{t}
                rec=g1.run_case(m,T); rec.update({'pattern':f'cosingleton_missing_{t}','family':'cosingleton_shift'}); recs.append(rec)
                print('m',m,'cosingle',t,'LB',rec.get('cycle_type_Pclass_LB'),'B8',rec.get('B8'),flush=True)
    # near-full complements and structured supports for larger primes
    for m in [19,23,29,31,37]:
        pats=[]
        pats.append(('singleton0',{0}))
        pats.append(('cosingleton_missing0',set(range(1,m))))
        pats.append(('cosingleton_missing1',set(range(m))-{1}))
        pats.append(('comp_pair_01',set(range(m))-{0,1}))
        pats.append(('comp_triple_012',set(range(m))-{0,1,2}))
        pats.append(('half_interval',set(range(m//2))))
        if m<=29:
            import random
            rng=random.Random(999+m)
            for k in [m//2, m-2, m-4]:
                if 1<=k<m:
                    T=set(rng.sample(range(m),k)); pats.append((f'rand_k{k}',T))
        for name,T in pats:
            rec=g1.run_case(m,T); rec.update({'pattern':name,'family':'large_m'}); recs.append(rec)
            print('m',m,name,'LB',rec.get('cycle_type_Pclass_LB'),'B8',rec.get('B8'),flush=True)
    out={'generated_seconds':time.time()-t0,'records':recs}
    path=os.path.join(ROOT,'output','g1d_sparse_orbit_check.json')
    with open(path,'w') as f: json.dump(out,f,indent=1)
    print('wrote',path,'n=',len(recs),'seconds',round(time.time()-t0,1))

if __name__=='__main__': main()
