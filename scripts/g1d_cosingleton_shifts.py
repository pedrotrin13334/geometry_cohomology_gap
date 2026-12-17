import json,os,sys,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g1
out=[]
for m in [17,19]:
 for t in range(m):
  T=set(range(m))-{t}
  rec=g1.run_case(m,T); rec.update({'pattern':f'cosingleton_missing_{t}','m':m})
  out.append(rec); print('m',m,'t',t,'LB',rec.get('cycle_type_Pclass_LB'),flush=True)
with open(os.path.join(ROOT,'output','g1d_cosingleton_shifts.json'),'w') as f: json.dump(out,f,indent=1)
