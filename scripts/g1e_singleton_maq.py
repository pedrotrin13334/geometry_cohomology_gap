#!/usr/bin/env python3
"""G1e: GAP MaximalAbelianQuotient certificate for all singleton T={t}
at m=11,13: verifies R image has order m^2>=17 in abelianization.
Output: output/g1e_singleton_maq.json
"""
import json,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1e_abelian_maq as maqmod
out=[]
for m in [11,13]:
 for t in range(m):
  res=maqmod.maq(m,{t},timeout=90)
  rec={'m':m,'t':t,'invs':res.get('invs'),'ord_R':res.get('ord_R'),'ord_S':res.get('ord_S'),
       'range_order':res.get('range_order'),'certifies_17':bool(res.get('ord_R',0)>=17)}
  out.append(rec); print(rec,flush=True)
with open(os.path.join(ROOT,'output','g1e_singleton_maq.json'),'w') as f: json.dump(out,f,indent=1)
