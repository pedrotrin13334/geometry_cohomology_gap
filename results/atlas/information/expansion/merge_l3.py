from pathlib import Path
HERE=Path('.')
parts=sorted(HERE.glob('l3_gibbs_*.tsv'))
header=None; rows=[]
for p in parts:
    lines=p.read_text().splitlines()
    if not lines: continue
    if header is None: header=lines[0]
    rows += [l for l in lines[1:] if l.strip()]
(HERE/'level3_gibbs.tsv').write_text('\n'.join([header]+rows)+'\n')
print('merged',len(rows),'rows from',len(parts),'chunks')
