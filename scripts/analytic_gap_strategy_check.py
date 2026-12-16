#!/usr/bin/env python3
"""Analytic gap strategy checks: p-group class-number bound + centralizers."""
import json, math, os, sys, collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
OUT=os.path.join(ROOT,'output')
def is_p_group(n):
    if n<=1: return None
    for p in (2,3,5,7,11,13):
        m=0; x=n
        while x%p==0: x//=p; m+=1
        if x==1: return p,m
    return None
def centralizer_stats(trans,out,A,m=3,R=8):
    S=len(trans); perms=[ir.level_perm(trans,out,s,m,A) for s in range(S)]
    n=A**m; ident=tuple(range(n)); seen={ident}; elems=[ident]; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for s in perms:
                h=ir.compose(s,g)
                if h not in seen: seen.add(h); elems.append(h); nxt.append(h)
        frontier=nxt
    order=len(elems); idx={g:i for i,g in enumerate(elems)}; gens=perms+[ir.inv_perm(p) for p in perms]
    parent=list(range(order))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: parent[rb]=ra
    for gi,g in enumerate(elems):
        for s in gens:
            union(gi,idx[ir.compose(ir.compose(s,g),ir.inv_perm(s))])
    cid=[find(i) for i in range(order)]
    ball={ident}; frontier=[ident]
    for r in range(1,R+1):
        nxt=[]
        for x in frontier:
            for g in gens:
                y=ir.compose(g,x)
                if y not in ball: ball.add(y); nxt.append(y)
        frontier=nxt
        if not nxt: break
    cnt=collections.Counter(cid[idx[g]] for g in ball); sizes=collections.Counter(cid)
    cent=[]
    for c,a in cnt.items(): cent.extend([order/sizes[c]]*a)
    inters=sorted(cnt.values()); cs=sorted(sizes[c] for c in cnt)
    return {'order':order,'classes_total':len(sizes),'ball':len(ball),'ball_classes':len(cnt),
            'class_size_min':cs[0],'class_size_med':cs[len(cs)//2],'class_size_max':cs[-1],
            'intersection_min':inters[0],'intersection_med':inters[len(inters)//2],'intersection_max':inters[-1],
            'centralizer_min':min(cent),'centralizer_med':sorted(cent)[len(cent)//2],
            'centralizer_max':max(cent)}
def main():
    audit=json.load(open(os.path.join(OUT,'atlas_gap_bound_audit.json')))
    p_rows=[]; failures=[]
    for r in audit['records']:
        ex=r['exact_l3']
        if ex.get('status')!='OK': continue
        pp=is_p_group(ex['order'])
        if not pp: continue
        p,m=pp; k=ex['classes_total']; S=r['S']
        alpha=math.log(k)/math.log(ex['order'])
        bound=(1-1/p)*(ex['order']**(1.0/max(1,S)))
        row={'name':r['name'],'kind':r['kind'],'S':S,'A':r['A'],'p':p,'exponent':m,
             'order':ex['order'],'classes':k,'alpha_g':alpha,'bound_S':bound,'pass_S':k>=bound,
             'h_exact':ex['h_exact'],'beta':ex['beta'],'saturation':ex['saturation_ball_over_order']}
        p_rows.append(row)
        if k<bound: failures.append(row)
    refs={
      'plateau_rev_level3': centralizer_stats([[0,1,0],[1,0,0]],[[0,1,2],[2,0,1]],3),
      'A5_4692_level3': centralizer_stats([[0,1,0],[1,0,0]], [[0,1,2],[1,2,3]],5) if False else None
    }
    # use actual 4692 table from other automata output
    try:
        d=json.load(open(os.path.join(OUT,'other_automata_direction_results.json')))
        byh={r['hash'][:10]:r for r in d['top_ranked_full']}
        rr=byh['4692a2ffae']
        refs['A5_4692_level3']=centralizer_stats(rr['trans'],rr['out'],5,3,8)
    except Exception as e:
        refs['A5_4692_level3']={'error':str(e)}
    out={'p_group_examples':len(p_rows),
         'p_group_by_S':{str(S):sum(1 for x in p_rows if x['S']==S) for S in sorted(set(x['S'] for x in p_rows))},
         'alpha_g_min':min(x['alpha_g'] for x in p_rows),
         'alpha_g_max':max(x['alpha_g'] for x in p_rows),
         'bound_S_failures':len(failures),
         'failure_examples':failures[:10],
         'reference_centralizer_stats':refs,
         'note':'bound uses S as upper bound for d(G); powerful criterion not checked for all rows; plateau G3 checked separately as not powerful via GAP.'}
    json.dump(out,open(os.path.join(OUT,'analytic_gap_strategy_check.json'),'w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k not in ('failure_examples',)},indent=1))
if __name__=='__main__': main()
