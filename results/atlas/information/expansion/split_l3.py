from pathlib import Path
HERE=Path('.')
files=['l3_named_actions.txt']+[f'l3_vH_{d}.txt' for d in range(2,10)]
lines=[]
for f in files:
    p=HERE/f
    if p.exists():
        lines += [l for l in p.read_text().splitlines() if l.startswith('ACT\t')]
fam={}
for l in lines:
    name=l.split('\t')[1]; fam.setdefault(name,[]).append(l)
cost={}
for name,ls in fam.items():
    N=int(ls[0].split('\t')[2]); cost[name]=N**3*len(ls)
chunks=[[] for _ in range(8)]; sums=[0]*8
for name in sorted(fam,key=lambda x:-cost[x]):
    j=min(range(8),key=lambda i:sums[i]); chunks[j].append(name); sums[j]+=cost[name]
for i,names in enumerate(chunks):
    (HERE/f'l3_chunk_{i+1}.txt').write_text('\n'.join('\n'.join(fam[n]) for n in names)+'\n')
    (HERE/f'run_l3_gibbs_{i+1}.py').write_text(f'''import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import gibbs_entropy as g
g.ACTIONS = HERE / "l3_chunk_{i+1}.txt"
g.OUT = HERE / "l3_gibbs_{i+1}.tsv"
g.OUT_JSON = HERE / "l3_gibbs_{i+1}.json"
g.MAX_VERTICES = 1200
g.KUBO_MAX_VERTICES = 0
g.main()
''')
print('families',len(fam),'lines',len(lines),'costs',sums)
