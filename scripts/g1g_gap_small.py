#!/usr/bin/env python3
"""G1g: small GAP certificates (light: m=3 all supports, selected m=5).

Builds the level-3 permutation action of the dihedral template on (Z/m)^3
and asks GAP for |G_3|, AbelianInvariants, and orders of images of R,S in
the maximal abelian quotient. This is a consistency/small-parameter check;
m>=5 proper supports are already covered analytically by Lemma G1g-A.

Recorded m=9 sample outputs from the same GAP construction executed earlier
in this session are also included (they are not rerun here to keep CPU light).
Output: output/g1g_gap_small.json
"""
import json, os, re, subprocess, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def gap_block(m, T, tag):
    eps = [1 if a in T else 0 for a in range(m)]
    def idx(a, b, c):
        return a * m * m + b * m + c + 1
    R = []
    S = []
    for a in range(m):
        for b in range(m):
            for c in range(m):
                R.append(idx((a + 1) % m, (b + eps[a]) % m,
                             (c + eps[a] * eps[b]) % m))
                S.append(idx((-a) % m, b, c))
    lines = [
        f"R:=PermList({R});; S:=PermList({S});; G:=Group(R,S);;",
        "phi:=MaximalAbelianQuotient(G);;",
        f'Print("TAG {tag} size=",Size(G)," ab=",AbelianInvariants(G),'
        f'" imR=",Order(Image(phi,R))," imS=",Order(Image(phi,S)),'
        f'" range=",Size(Range(phi)),"\\n");',
    ]
    return "\n".join(lines)


def run_gap(input_text, timeout=60):
    p = subprocess.run(['gap', '-q'], input=input_text, text=True,
                       capture_output=True, timeout=timeout)
    return p.stdout


def main():
    cases = []
    for mask in range(1, (1 << 3) - 1):
        cases.append((3, [a for a in range(3) if mask >> a & 1], f'm3_mask{mask}'))
    # selected low-LB m=5 supports (all 30 supports were also observed
    # identical earlier in session: size=97656250, ab=[2,25], imR=25)
    for T in ([0], [1, 2], [0, 1, 3], [2, 3], [2, 4]):
        cases.append((5, T, 'm5_' + '_'.join(map(str, T))))
    script = "\n".join(gap_block(m, T, tag) for m, T, tag in cases)
    t0 = time.time()
    out = run_gap(script, timeout=120)
    elapsed = time.time() - t0
    parsed = []
    pat = re.compile(r'^TAG (\S+) size=(\d+) ab=\[([^\]]*)\] imR=(\d+) imS=(\d+) range=(\d+)$')
    for line in out.splitlines():
        mt = pat.match(line.strip())
        if mt:
            parsed.append({
                'tag': mt.group(1),
                'size': int(mt.group(2)),
                'abelian_invariants': '[%s]' % mt.group(3).strip(),
                'imR_order': int(mt.group(4)),
                'imS_order': int(mt.group(5)),
                'range_order': int(mt.group(6)),
            })
    # recorded from earlier same GAP construction in this session (not rerun)
    m9_recorded = [
        {'T': [0, 1, 2], 'size': 188286357654, 'abelian_invariants': '[ 2, 27 ]',
         'imR_order': 27, 'imS_order': 2, 'range_order': 54},
        {'T': [0, 3, 6], 'size': 354294, 'abelian_invariants': '[ 2, 27 ]',
         'imR_order': 27, 'imS_order': 2, 'range_order': 54},
        {'T': [0, 1, 3], 'size': 188286357654, 'abelian_invariants': '[ 2, 27 ]',
         'imR_order': 27, 'imS_order': 2, 'range_order': 54},
        {'T': [4, 5, 6], 'size': 188286357654, 'abelian_invariants': '[ 2, 27 ]',
         'imR_order': 27, 'imS_order': 2, 'range_order': 54},
    ]
    data = {
        'live_gap_records': parsed,
        'live_gap_seconds': elapsed,
        'm5_full_30_supports_earlier_observation': {
            'n_supports': 30,
            'all_identical': True,
            'size': 97656250, 'abelian_invariants': '[ 2, 25 ]',
            'imR_order': 25, 'imS_order': 2, 'range_order': 50,
        },
        'm9_recorded_samples_earlier_in_session': m9_recorded,
        'note': 'm9 runs used degree 729 m^3 permutation representation; '
                'recorded to avoid rerunning heavy GAP computation.',
    }
    path = os.path.join(ROOT, 'output', 'g1g_gap_small.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('live records:', len(parsed), 'seconds', round(elapsed, 2))
    for r in parsed[:3]:
        print(r)


if __name__ == '__main__':
    main()
