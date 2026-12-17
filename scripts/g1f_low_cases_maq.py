#!/usr/bin/env python3
"""G1f: clear all exhaustive-census supports with algebraic pair-LB < 17
for m=11 and m=13 using rigorous GAP MaximalAbelianQuotient certificates.

For each support T whose census pair lower bound is <17, run GAP on G_3
(degree m^3) to obtain an actual epimorphism G_3 -> Ab and record
AbelianInvariants(Range(iso)), Order(Image(iso,R)), Order(Image(iso,S)).
If ord(image R) >= 17, the 17 words R^j, -8<=j<=8, lie in B_8 and have
pairwise distinct images in an abelian quotient, hence occupy >=17 distinct
G_3-conjugacy classes (17-power abelian tariff, Lemma G2b-2).

Output: output/g1f_low_cases_maq.json
"""
import concurrent.futures as cf
import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))


def worker(m, mask, lb):
    import g1e_abelian_maq as gm
    T = sorted(i for i in range(m) if (mask >> i) & 1)
    res = gm.maq(m, set(T), timeout=180)
    rec = {
        'm': m,
        'mask': mask,
        'cycle_type_Pclass_LB': lb,
        'T_size': len(T),
        'T': T,
        'complement_size': m - len(T),
    }
    rec.update(res)
    rec['certifies_17_by_ordR'] = bool(rec.get('ord_R', 0) >= 17)
    rec['certifies_17_by_classic_orders'] = bool(
        rec.get('ord_R', 0) >= 17 or rec.get('ord_S', 0) >= 17 or
        max(rec.get('invs', [0])) >= 17
    )
    return rec


def main():
    cases = []
    for m in (11, 13):
        path = os.path.join(ROOT, 'output', f'g1f_census_m{m}.tsv')
        for line in open(path):
            if line.startswith('mask'):
                continue
            mask, lb = map(int, line.split())
            if lb < 17:
                cases.append((m, mask, lb))
    print('total low cases', len(cases), flush=True)
    t0 = time.time()
    out = []
    done = 0
    with cf.ProcessPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(worker, m, mask, lb) for (m, mask, lb) in cases]
        for fut in cf.as_completed(futs):
            rec = fut.result()
            out.append(rec)
            done += 1
            if done % 25 == 0 or done == len(cases):
                el = time.time() - t0
                print(f'progress {done}/{len(cases)} elapsed={el:.1f}s', flush=True)
    # deterministic order
    out.sort(key=lambda r: (r['m'], r['mask']))
    path = os.path.join(ROOT, 'output', 'g1f_low_cases_maq.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path, 'records', len(out), 'elapsed', round(time.time() - t0, 1), flush=True)
    for m in (11, 13):
        sub = [r for r in out if r['m'] == m]
        n_ordR = sum(r.get('certifies_17_by_ordR', False) for r in sub)
        n_cls = sum(r.get('certifies_17_by_classic_orders', False) for r in sub)
        ordR_vals = {}
        invs_vals = {}
        for r in sub:
            ordR_vals[r.get('ord_R')] = ordR_vals.get(r.get('ord_R'), 0) + 1
            key = str(r.get('invs'))
            invs_vals[key] = invs_vals.get(key, 0) + 1
        print(f'm={m}: n={len(sub)} cert_by_ordR={n_ordR} cert_by_orders={n_cls} '
              f'ordR_hist={ordR_vals} invs_hist={invs_vals}', flush=True)


if __name__ == '__main__':
    main()
