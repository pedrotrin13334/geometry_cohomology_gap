import sqlite3, math
from pathlib import Path
HERE=Path(__file__).resolve().parent; DB=HERE.parent/'data'/'atlas_extended.sqlite'
lines=(HERE/'level3_gibbs.tsv').read_text().splitlines()
header=lines[0].split('\t'); idx={h:i for i,h in enumerate(header)}
rec={}
for l in lines[1:]:
    p=l.split('\t')
    if len(p)<len(header): continue
    name=p[idx['name']]; w=p[idx['weight']]
    r=rec.setdefault(name,{})
    if w=='uniform':
        r['q']=float(p[idx['heat_capacity']]); r['m2']=float(p[idx['m2']])
    elif w=='skew': r['H']=float(p[idx['entropy_bits']])
    elif w=='kubo_mori' and p[idx['kubo_mori_bits']]:
        r['kubo']=float(p[idx['kubo_mori_bits']])
con=sqlite3.connect(DB); cur=con.cursor()
updated=0
for name,r in rec.items():
    base=name[:-3] if name.endswith('_L3') else name
    row=cur.execute("select alpha,iota from campaign_bits where name=? and n=3",(base,)).fetchone()
    if not row: continue
    a,i=row; q=r.get('q'); H=r.get('H')
    if a is None or i is None or q is None: continue
    ind=math.sqrt(a*a+i*i+q*q)
    cur.execute("update campaign_bits set heat_capacity=?,gibbs_information=?,information_index=?,status='complete' where name=? and n=3",(q,H,ind,base))
    cur.execute("update tree_axis set heat_capacity=?,gibbs_skew_entropy=?,gibbs_m2=?,kubo_mori_bits=? where name=? and n=3",(q,H,r.get('m2'),r.get('kubo'),base))
    updated+=1
con.commit()
print('updated level-3 rows',updated,'of',len(rec))
print('q range',min(r['q'] for r in rec.values()),max(r['q'] for r in rec.values()))
