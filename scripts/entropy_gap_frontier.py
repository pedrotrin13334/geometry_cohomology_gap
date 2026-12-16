#!/usr/bin/env python3
"""Empirical entropy-gap frontier for the exact-class obstruction."""
import json, math, os, statistics, collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'output')
def corr(xs,ys):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))**.5
    return num/den if den else None
def q(vals,p):
    if not vals: return None
    s=sorted(vals); return s[int(p*(len(s)-1))]
rows=[]
# exact rerank
d=json.load(open(os.path.join(OUT,'exact_class_rerank_results.json')))
for c in d['all_cores_summary']:
    if c.get('l3_status')!='OK': continue
    h_t=c.get('proxy_ball_h_type'); h_e=c.get('l3_h_exact'); sat=c.get('l3_saturation')
    if h_t is None or h_e is None: continue
    rows.append({'source':'exact_rerank','id':c['core_id'],'A':c['A'],'r':c['reduced_states'],
        'stage1':c['proxy_stage1'],'stage2':c['proxy_stage2'],'alpha':c['rows_alpha_class'],
        'comp':c.get('comp_rate'),'h_type':h_t,'h_exact':h_e,'margin':c.get('proxy_ball_margin'),
        'beta':c.get('proxy_ball_beta'),'sat':sat,'order':c.get('l3_order'),
        'classes':c.get('l3_classes_total'),'ball':c.get('l3_ball'),
        'E_cl':c.get('l3_classes_met_ball'),'E_type':c.get('proxy_ball_types')})
# exhaustive census
c=json.load(open(os.path.join(OUT,'exhaustive_small_core_census.json')))
for r in c['records']:
    ex=r.get('exact_l3') or {}
    if ex.get('status')!='OK': continue
    b=r.get('proxy_ball') or {}; f=r.get('features') or {}
    h_t=b.get('h_type'); h_e=ex.get('h_exact_final'); sat=ex.get('saturation_ball_over_order')
    if h_t is None or h_e is None: continue
    rows.append({'source':'small_census','id':r['cid'],'A':r['A'],'r':r['S'],
        'stage1':r['stage1'],'stage2':r['stage2'],'alpha':f.get('alpha_class'),
        'comp':f.get('comp_rate'),'h_type':h_t,'h_exact':h_e,'margin':b.get('margin'),
        'beta':b.get('beta'),'sat':sat,'order':ex.get('order'),
        'classes':ex.get('classes_total'),'ball':ex.get('final',{}).get('ball'),
        'E_cl':ex.get('final',{}).get('exact_classes'),'E_type':b.get('types')})
def enrich(r):
    h_t=r['h_type']; h_e=r['h_exact']; sat=r['sat']
    r['split_gap']=h_e-h_t
    r['split_ratio']=h_e/h_t if h_t and h_t>1e-9 else None
    r['unsat']= sat is not None and sat<0.5
    r['finite_or_sat']= sat is not None and sat>=0.5
    if r.get('order') and r.get('classes') and r['order']>1 and r['classes']>0:
        r['alpha_g']=math.log(r['classes'])/math.log(r['order'])
    return r
rows=[enrich(r) for r in rows]
# subsets
unsat_s1=[r for r in rows if r['stage1'] and r['unsat']]
unsat_all=[r for r in rows if r['unsat']]
s1_all=[r for r in rows if r['stage1']]
def summ(arr,label):
    if not arr: return {'label':label,'n':0}
    return {'label':label,'n':len(arr),
      'h_type_med':round(statistics.median([r['h_type'] for r in arr]),4),
      'h_exact_med':round(statistics.median([r['h_exact'] for r in arr]),4),
      'h_exact_min':round(min(r['h_exact'] for r in arr),4),
      'h_exact_q10':round(q([r['h_exact'] for r in arr],0.1),4),
      'h_exact_q90':round(q([r['h_exact'] for r in arr],0.9),4),
      'split_gap_med':round(statistics.median([r['split_gap'] for r in arr]),4),
      'split_ratio_med':round(statistics.median([r['split_ratio'] for r in arr if r['split_ratio'] is not None]),4),
      'corr_htype_hexact':round(corr([r['h_type'] for r in arr],[r['h_exact'] for r in arr]),4),
      'n_htype_le35':sum(1 for r in arr if r['h_type']<=0.35),
      'n_hexact_le35':sum(1 for r in arr if r['h_exact']<=0.35),
      'n_both_le35':sum(1 for r in arr if r['h_type']<=0.35 and r['h_exact']<=0.35),
      'n_hexact_le35_stage2':sum(1 for r in arr if r['h_exact']<=0.35 and r['stage2']),
    }
summaries=[summ(rows,'all_exact_l3_ok'),summ(s1_all,'stage1'),
           summ(unsat_all,'unsaturated_all'),summ(unsat_s1,'stage1_unsaturated')]
# binned frontier for stage1 unsaturated: min h_exact by h_type bin
bins=collections.defaultdict(list)
for r in unsat_s1:
    b=round(math.floor(r['h_type']/0.1)*0.1,1)
    bins[b].append(r['h_exact'])
frontier=[{'h_type_bin':k,'n':len(v),'min_h_exact':round(min(v),4),
           'median_h_exact':round(statistics.median(v),4)} for k,v in sorted(bins.items())]
# Pareto frontier points stage1 unsaturated by (h_type, h_exact, sat)
pts=sorted(unsat_s1,key=lambda r:(r['h_type'],r['h_exact']))
pareto=[]; best=9
for r in pts:
    if r['h_exact']<best:
        best=r['h_exact']; pareto.append(r)
# key cases
best_unsat_s1=sorted(unsat_s1,key=lambda r:r['h_exact'])[:15]
low_htype_unsat_s1=sorted(unsat_s1,key=lambda r:r['h_type'])[:15]
# key structural cases E_cl/E_type
cases=[r for r in rows if r['id'] in ('1e8b0b7a45','25e820d68965','4692a2ffae','43d44da59b') or (r['id'] and 'A3S2_0147' in r['id'])]
out={'n_rows':len(rows),'summaries':summaries,'frontier_bins_stage1_unsat':frontier,
     'pareto_stage1_unsat':[{k:r.get(k) for k in ('source','id','A','r','h_type','h_exact','split_gap','split_ratio','sat','margin','alpha','order','classes','E_cl','E_type')} for r in pareto[:30]],
     'best_unsat_stage1_by_h_exact':[{k:r.get(k) for k in ('source','id','A','r','h_type','h_exact','split_ratio','sat','margin','alpha','order','classes','E_cl','E_type')} for r in best_unsat_s1],
     'lowest_htype_unsat_stage1':[{k:r.get(k) for k in ('source','id','A','r','h_type','h_exact','split_ratio','sat','margin','alpha','order','classes','E_cl','E_type')} for r in low_htype_unsat_s1],
     'key_cases':[{k:r.get(k) for k in ('source','id','A','h_type','h_exact','split_ratio','sat','margin','alpha','order','classes','E_cl','E_type','stage1')} for r in cases]}
os.makedirs(OUT,exist_ok=True)
json.dump(out,open(os.path.join(OUT,'entropy_gap_frontier.json'),'w'),indent=1)
print('n_rows',len(rows))
for s in summaries: print(s)
print('frontier',frontier)
print('pareto top',len(pareto),[(round(r['h_type'],3),round(r['h_exact'],3),round(r['sat'],2),r['id']) for r in pareto[:10]])
print('key')
for r in cases: print({k:r.get(k) for k in ('id','h_type','h_exact','split_ratio','sat','margin','alpha','order','classes','E_cl','E_type','stage1')})
