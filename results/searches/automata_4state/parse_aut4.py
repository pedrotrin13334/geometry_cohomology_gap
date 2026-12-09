import ast, glob, csv, collections

def load(paths):
    rows=[]; buf=None
    for path in paths:
        for line in open(path):
            line=line.rstrip('\n')
            if line.startswith('RES|'):
                if buf: rows.append(buf)
                buf=line
            elif buf is not None and line and not line.startswith('RES'):
                buf+=line
    if buf: rows.append(buf)
    data=[]
    for rec in rows:
        p=rec.split('|')
        if len(p)!=8: continue
        try:
            idx=int(p[1]); tr=ast.literal_eval(p[2]); o=ast.literal_eval(p[3])
            orders=ast.literal_eval(p[4]); ks=ast.literal_eval(p[5])
            eta2=float(p[6]); eta3=float(p[7])
        except Exception: continue
        data.append((idx,tr,o,orders,ks,eta2,eta3))
    return data

paths=sorted(glob.glob('/tmp/aut4_[0-7].txt'))
data=load(paths)
print('records',len(data))
growing=[r for r in data if r[3][2]>r[3][1]>r[3][0]]
print('growing',len(growing))
scored=[r for r in data if r[6]>-1]
print('eta3 scored',len(scored))
scored.sort(key=lambda r:r[6])
for r in scored[:20]:
    print(f"idx={r[0]} tr={r[1]} o={r[2]} ord={r[3]} ks={r[4]} eta2={r[5]:.3f} eta3={r[6]:.3f}")
with open('/tmp/aut4_scored.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['index','transitions','outputs','orders','classes','eta2','eta3'])
    for r in scored: w.writerow(r)
print('saved /tmp/aut4_scored.csv')
