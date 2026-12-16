#!/usr/bin/env python3
"""Save proper-quotient witness audit and longrun_03 monolithic counterexample."""
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'output')
files=[('atlas26',os.path.join(OUT,'quotient_lower_bound_audit.json')),
       ('rerank110',os.path.join(OUT,'quotient_witness_census.json')),
       ('census44',os.path.join(OUT,'quotient_witness_census_small.json'))]
summary={}
for label,fn in files:
    d=json.load(open(fn)); recs=d['records']; tot=0; prop=0; fails=[]
    for rec in recs:
        res=rec.get('result') or {}
        if res.get('status')!='OK': continue
        tot+=1; order=res.get('order'); qs=res.get('quotients',{})
        proper=[(k,v) for k,v in qs.items() if v.get('Q_size',order)<order]
        if not proper:
            fails.append(rec.get('name') or rec.get('core_id') or rec.get('cid')); continue
        bt,bv=max(proper,key=lambda kv:kv[1].get('E_cl_Q',0))
        if bv.get('E_cl_Q',0)>=17: prop+=1
        else: fails.append(rec.get('name') or rec.get('core_id') or rec.get('cid'))
    summary[label]={'total':tot,'proper_witness_ge17':prop,'failures':len(fails),'failure_ids':fails[:50]}
summary['counterexample_universal_proper_quotient_witness']={
  'name':'longrun_03_d7a1e5a3','order':41472,'unique_minimal_normal_order':64,
  'quotient_GM_order':648,'quotient_GM_classes':14,'E_cl_ball':36,
  'h_exact':0.448,'conclusion':'no proper quotient can witness >=17; universal proper quotient-witness statement false'}
json.dump(summary,open(os.path.join(OUT,'proper_quotient_witness_audit.json'),'w'),indent=1)
print({k:(v if k!='counterexample_universal_proper_quotient_witness' else 'saved') for k,v in summary.items() if k not in ('failures',)})
