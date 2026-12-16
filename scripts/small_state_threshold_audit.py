#!/usr/bin/env python3
"""Consolidated audit of reduced Mealy state counts among stage-1/stage-2
records across all accumulated output JSON files."""
import collections, glob, json, os, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output')


def get_rs(x):
    rs = x.get('reduced_states')
    if rs is None and isinstance(x.get('minimization'), dict):
        rs = x['minimization'].get('reduced_states')
    if rs is None and 'k1_v2' in x:
        rs = x.get('k1_v2')
    return rs if isinstance(rs, int) else None


def main():
    t0 = time.time()
    per_file = {}
    all_s1 = []
    all_s2 = []
    for p in sorted(glob.glob(os.path.join(OUT, '*.json'))):
        try:
            d = json.load(open(p))
        except Exception:
            continue
        recs = []

        def walk(x):
            if isinstance(x, dict):
                keys = set(x.keys())
                if any(k in keys for k in ('reduced_states', 'k1_v2', 'minimization', 'S')) and \
                   any(k in keys for k in ('stage1', 'proxy_stage1', 'stage1_proxy', 'ball', 'flags', 'features')):
                    s1 = bool(x.get('stage1') is True or x.get('proxy_stage1') is True or
                              (isinstance(x.get('flags'), dict) and x['flags'].get('stage1')) or
                              (isinstance(x.get('ball'), dict) and x['ball'].get('stage1')) or
                              (isinstance(x.get('features'), dict) and x['features'].get('stage1')))
                    s2 = bool(x.get('stage2') is True or x.get('proxy_stage2') is True or
                              (isinstance(x.get('flags'), dict) and x['flags'].get('stage2')) or
                              (isinstance(x.get('ball'), dict) and x['ball'].get('stage2')) or
                              (isinstance(x.get('features'), dict) and x['features'].get('stage2')))
                    if s1 or s2:
                        recs.append({'reduced_states': get_rs(x), 'S': x.get('S'),
                                     'A': x.get('A'), 'stage1': s1, 'stage2': s2,
                                     'name': x.get('name') or x.get('core_id') or x.get('cid') or x.get('hash')})
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
        if recs:
            s1recs = [r for r in recs if r['stage1']]
            s2recs = [r for r in recs if r['stage2']]
            all_s1.extend(s1recs); all_s2.extend(s2recs)
            per_file[os.path.basename(p)] = {
                'stage1_n': len(s1recs),
                'stage1_reduced_states': dict(collections.Counter(r['reduced_states'] for r in s1recs)),
                'stage2_n': len(s2recs),
                'stage2_reduced_states': dict(collections.Counter(r['reduced_states'] for r in s2recs)),
            }
    big1 = [r for r in all_s1 if r['reduced_states'] is not None and r['reduced_states'] >= 5]
    big2 = [r for r in all_s2 if r['reduced_states'] is not None and r['reduced_states'] >= 5]
    # dedup named records for global tally
    tally1 = collections.Counter(r['reduced_states'] for r in all_s1)
    tally2 = collections.Counter(r['reduced_states'] for r in all_s2)
    out = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'per_file': per_file,
        'global_stage1_reduced_states': dict(tally1),
        'global_stage2_reduced_states': dict(tally2),
        'stage1_with_reduced_ge5_count': len(big1),
        'stage2_with_reduced_ge5_count': len(big2),
        'stage1_reduced_ge5_examples': big1[:20],
        'stage2_reduced_ge5_examples': big2[:20],
    }
    json.dump(out, open(os.path.join(OUT, 'small_state_threshold_audit.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ('per_file',)}, indent=1))
    print('files:', list(per_file))


if __name__ == '__main__':
    main()
