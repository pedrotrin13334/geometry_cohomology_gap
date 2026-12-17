#!/usr/bin/env python3
"""Route B/C diagnostic checks: two-sided transfer, fixed-R stabilization,
diagonal/radius-growth multipliers, typical-fiber T metrics, Fink ceiling.

Read-only on atlas data; writes output/routeBC_transfer_checks.json.
"""
import json, math, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_tower(d):
    p=os.path.join(ROOT,'results','atlas',f'alt_growing_exact_classes_d{d}.json')
    return json.load(open(p)) if os.path.exists(p) else None

data={d:load_tower(d) for d in range(2,7)}
out={}

# fixed-R stabilization across depths
fixed={}
for R in range(0,9):
    vals={}
    for d,x in data.items():
        if x:
            rows={r['R']:r for r in x['rows']}
            if R in rows:
                vals[str(d)]={'ball':rows[R]['ball'],
                              'exact_invariants':rows[R]['exact_invariants'],
                              'cycle_types':rows[R]['cycle_types']}
    if vals: fixed[str(R)]=vals
out['fixed_R_stabilization']=fixed

# diagonal data and multipliers
diag={}
for d,x in data.items():
    if x:
        rows={r['R']:r for r in x['rows']}
        R=2*d
        if R in rows:
            r=rows[R]
            diag[str(d)]={'R':R,'ball':r['ball'],
                'exact_invariants':r['exact_invariants'],
                'cycle_types':r['cycle_types'],
                'rate_exact':math.log(r['exact_invariants'])/R,
                'rate_types':math.log(r['cycle_types'])/R,
                'rate_ball':math.log(r['ball'])/R}
out['diagonal']=diag
mult={}
for a,b in [(2,3),(3,4)]:
    if str(a) in diag and str(b) in diag:
        mult[f'{a}->{b}']={
            'exact_ratio':diag[str(b)]['exact_invariants']/diag[str(a)]['exact_invariants'],
            'cycle_ratio':diag[str(b)]['cycle_types']/diag[str(a)]['cycle_types'],
            'ball_ratio':diag[str(b)]['ball']/diag[str(a)]['ball']}
out['diagonal_multipliers']=mult

# radius-growth ratios R -> R+2 (within same level)
rg={}
for d,x in data.items():
    if x:
        rows={r['R']:r for r in x['rows']}
        rr={}
        for R in sorted(rows):
            if R+2 in rows:
                r,r2=rows[R],rows[R+2]
                rr[f'{R}->{R+2}']={
                    'ball_ratio':r2['ball']/r['ball'],
                    'exact_ratio':r2['exact_invariants']/r['exact_invariants'],
                    'cycle_ratio':r2['cycle_types']/r['cycle_types']}
        rg[str(d)]=rr
out['radius_growth']=rg

# two-sided transfer log bound check: log f_{W_d}(R)-log f_{W_{d-1}}(R) <= log|K|
transfer={}
for d in range(3,7):
    x,xp=data[d],data[d-1]
    if not x or not xp: continue
    rows={r['R']:r for r in x['rows']}
    rowsp={r['R']:r for r in xp['rows']}
    logK=x['log_order']-xp['log_order']
    rec={}
    for R in sorted(set(rows)&set(rowsp)):
        df=math.log(rows[R]['exact_invariants'])-math.log(rowsp[R]['exact_invariants'])
        rec[str(R)]={'log_f_d':math.log(rows[R]['exact_invariants']),
                     'log_f_prev':math.log(rowsp[R]['exact_invariants']),
                     'log_ratio':df,'log_kernel':logK,
                     'transfer_upper_ok':df <= logK+1e-9}
    transfer[f'{d-1}->{d}']=rec
out['two_sided_transfer_checks']=transfer

# typical-fiber T diagnostics on D4 fiber histogram
fh=json.load(open(os.path.join(ROOT,'results','atlas','alt_D4_fiber_histogram.json')))
fd={r['R']:r for r in fh['fiber_distribution']}
rows={r['R']:r for r in fh['rows']}
diagT=[]
for R in range(1,9):
    rec={'R':R,'ball':rows[R]['ball'],'invariants':rows[R]['invariants'],
         'max_fiber':rows[R]['max_fiber'],'beta':rows[R]['beta'],
         'gamma_max':rows[R]['gamma_max'],'margin':rows[R]['margin']}
    # available mass bins from fiber_distribution
    bins={}
    fr=fd.get(R,{})
    for key,T in [('mass_le_8',8),('mass_le_16',16),('mass_le_32',32)]:
        if key in fr:
            mass=fr[key]
            frac=mass
            lower_classes=rows[R]['ball']*frac/T
            bins[str(T)]={
                'mass_fraction':frac,
                'delta_upper':-math.log(frac)/R if frac>0 else None,
                'lower_class_bound':lower_classes,
                'rate_lower':math.log(lower_classes)/R if lower_classes>0 else None,
                'beta_minus_delta':rows[R]['beta']
                    - (-math.log(frac)/R if frac>0 else 0)}
    rec['bins']=bins
    diagT.append(rec)
out['typical_fiber_T_diagnostics']=diagT
# R=8 additional bin 64 from mass_concentration
mc=fh.get('mass_concentration_R8',{})
out['mass_concentration_R8']=mc
if 'le_64' in mc:
    frac=mc['le_64']; R=8; T=64; ball=rows[8]['ball']
    out['T_R8_threshold_64']={
        'mass_fraction':frac,
        'delta_upper':-math.log(frac)/R,
        'lower_class_bound':ball*frac/T,
        'rate_lower':math.log(ball*frac/T)/R,
        'beta':rows[8]['beta'],
        'beta_minus_delta':rows[8]['beta']+math.log(frac)/R}

# Illustrative Fink sigma ceiling for linear M_i (not a theorem for all towers)
dims=[5,6,7,8,9,10]
sig=[]
for n in range(1,len(dims)+1):
    ds=dims[:n]
    Ms=[2*d for d in ds]  # illustrative local diameter ~2d
    num=sum(math.log(d) for d in ds)
    den=sum(math.log(d)+math.log(M) for d,M in zip(ds,Ms))
    sig.append({'n':n,'dims':ds,'sigma_n':num/den})
out['fink_sigma_illustrative']=sig

path=os.path.join(ROOT,'output','routeBC_transfer_checks.json')
with open(path,'w') as f: json.dump(out,f,indent=1)
print(json.dumps({
 'diag':diag,'mult':mult,'T_R8_64':out.get('T_R8_threshold_64'),
 'fink':sig,
 'transfer_sample':out['two_sided_transfer_checks'].get('4->5',{})
}, indent=1)[:4000])
