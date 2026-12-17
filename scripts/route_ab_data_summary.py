#!/usr/bin/env python3
"""Summarize atlas alternating-tower data for Route B (radius growth and
typical-fiber/transfer checks).  Read-only; writes output/route_ab_data_summary.json."""
import json, math, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(d):
    p=os.path.join(ROOT,'results','atlas',f'alt_growing_exact_classes_d{d}.json')
    return json.load(open(p))

out={'diagonal':{}, 'radius_growth':{}, 'fiber_hist':{}}
for d in range(2,7):
    x=load(d)
    rows={r['R']:r for r in x['rows']}
    R=2*d
    if R in rows:
        r=rows[R]
        out['diagonal'][str(d)]={'R':R,'ball':r['ball'],
            'exact_invariants':r['exact_invariants'],
            'cycle_types':r['cycle_types'],
            'log_exact':math.log(r['exact_invariants']),
            'rate_exact':math.log(r['exact_invariants'])/R,
            'rate_types':math.log(r['cycle_types'])/R}
    # radius-growth ratios for available R where R+2 present
    rr={}
    for r in x['rows']:
        if r['R']+2 in rows:
            r2=rows[r['R']+2]
            rr[f'{r["R"]}->{r["R"]+2}']={
                'ball_ratio':r2['ball']/r['ball'],
                'exact_ratio':r2['exact_invariants']/r['exact_invariants'],
                'cycle_ratio':r2['cycle_types']/r['cycle_types']}
    out['radius_growth'][str(d)]=rr

# diagonal multipliers between successive depths
diag=out['diagonal']
for a,b in [(2,3),(3,4),(4,5),(5,6)]:
    if str(a) in diag and str(b) in diag:
        out.setdefault('diagonal_multipliers',{})[f'{a}->{b}']={
            'exact_ratio':diag[str(b)]['exact_invariants']/diag[str(a)]['exact_invariants'],
            'cycle_ratio':diag[str(b)]['cycle_types']/diag[str(a)]['cycle_types'],
            'ball_ratio':diag[str(b)]['ball']/diag[str(a)]['ball'] if diag[str(b)]['ball']<500000 else None}

# fiber histogram key quantities
try:
    fh=json.load(open(os.path.join(ROOT,'results','atlas','alt_D4_fiber_histogram.json')))
    out['fiber_hist']={k:fh.get(k) for k in
        ['point_count','identity_invariant_fiber_at_R8','top_fibers_at_R8',
         'median_fiber_law','mass_concentration_R8','typical_fiber_lemma_T',
         'entropy_gap_lemma_F','fiber_distribution']}
except Exception as e:
    out['fiber_hist']['error']=str(e)

path=os.path.join(ROOT,'output','route_ab_data_summary.json')
with open(path,'w') as f: json.dump(out,f,indent=1)
print(json.dumps({k:out[k] for k in ['diagonal','diagonal_multipliers','fiber_hist']}, indent=1)[:4000])
