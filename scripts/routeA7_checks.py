#!/usr/bin/env python3
"""Route A7 light obstruction / cap / ledger checks.

No expensive BFS: reads the exact Route A5 JSON outputs, computes exact
p-ary partition cycle-type caps B_p(p^r) for small r, checks universal
upper bounds against exact quotient type counts, and summarizes the
depth-marker budget consequences of existing exact fpf data.

Writes output/routeA7_checks.json.
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pary_partition_count(p, r):
    """Number of partitions of p^r into powers of p (cycle-type cap for
    a p-group on p^r points). Exact DP."""
    N = p ** r
    parts = [p ** i for i in range(r + 1)]
    dp = [0] * (N + 1)
    dp[0] = 1
    for part in parts:
        for s in range(part, N + 1):
            dp[s] += dp[s - part]
    return dp[N]


def elementary_upper_product(p, r):
    """prod_{j=0}^{r-1} (p^j + 1), an upper bound on B_p(p^r)."""
    v = 1
    for j in range(r):
        v *= (p ** j + 1)
    return v


def min_r_upper_bound(p, log_target_natural):
    """Smallest r with (r(r+1)/2) log p >= log_target_natural.

    Since B_p(p^r) <= p^{r(r+1)/2}, any localized type supply t
    requires p^{r(r+1)/2} >= t.
    """
    r = 1
    while r * (r + 1) / 2.0 * math.log(p) < log_target_natural:
        r += 1
    return r


def choose_depths_budget(costs, R):
    """Max number of distinct depth markers fitting sum cost <= R.
    costs: dict depth -> min word length. Light greedy (take cheapest)."""
    vals = sorted(costs.values())
    total = 0
    k = 0
    for v in vals:
        if total + v <= R:
            total += v
            k += 1
        else:
            break
    return {'R': R, 'max_depth_markers': k, 'cost_used': total,
            'k_over_R': round(k / R, 4) if R else None}


def main():
    out = {
        'pary_partition_caps': {},
        'global_quotient_type_cap_checks': {},
        'window_lower_thresholds': {},
        'depth_marker_budget_from_A5': {},
        'notes': [
            'B_p(p^r) counts partitions of p^r into powers of p; it '
            'bounds the cycle-type count of any p-group on p^r points.',
            'Elementary bound: B_p(p^r) <= prod_{j=0}^{r-1}(p^j+1) '
            '<= p^{r(r+1)/2}, hence log_p B_p(p^r) <= r(r+1)/2.',
            'Exact DP values computed for r <= 10 only (light run).',
        ],
    }

    # 1. Exact p-ary partition cap tables.
    for p in (2, 3):
        rows = []
        for r in range(1, 11):
            B = pary_partition_count(p, r)
            U = elementary_upper_product(p, r)
            assert B <= U
            assert U <= p ** (r * (r + 1) // 2)
            rows.append({
                'r': r, 'N': p ** r, 'B_exact': B,
                'log2_B_exact': round(math.log2(B), 4),
                'upper_product': U,
                'log2_upper_product': round(math.log2(U), 4),
                'log_p_upper_bound_rr1_over_2': r * (r + 1) // 2,
            })
        out['pary_partition_caps'][str(p)] = rows

    # 2. Check exact quotient type counts from Route A5 group audit
    #    against the cap B_p(p^r). Level quotient G_n acts on p^n points.
    ga = json.load(open(os.path.join(ROOT, 'output',
                                     'routeA5_group_audit.json')))
    fam_to_p = {'grigorchuk': 2, 'basilica': 2, 'bellaterra': 2, 'gs3': 3}
    for fam, levels in ga['families'].items():
        p = fam_to_p[fam]
        rows = []
        for n_str, info in levels.items():
            n = int(n_str)
            tau = info['num_cycle_types']
            cap = pary_partition_count(p, n)
            rows.append({
                'level': n, 'tau_G_n': tau, 'B_p_pr': cap,
                'satisfies_cap': tau <= cap,
                'ratio_tau_over_cap': round(tau / cap, 4),
            })
            assert tau <= cap
        out['global_quotient_type_cap_checks'][fam] = rows

    # 3. Lower threshold on remaining depth r for positive-density
    #    localized type supply t >= c R (use c=1 for illustration).
    for p in (2, 3):
        rows = []
        for R in [10 ** 3, 10 ** 6, 10 ** 9, 10 ** 12, 10 ** 18]:
            r_upper = min_r_upper_bound(p, math.log(R))
            rows.append({
                'R': R, 'p': p,
                'required_r_from_upper_bound_c1': r_upper,
                'log_p_R_over_loglog_note':
                    'r(r+1)/2 >= log_p R, so r=Omega(sqrt(log R))',
            })
        out['window_lower_thresholds'][str(p)] = rows

    # 4. Depth-marker budget consequence from exact Route A5 fpf data.
    ba = json.load(open(os.path.join(ROOT, 'output',
                                     'routeA5_ball_audit.json')))
    for label, info in ba['localized_fpf_bfs'].items():
        costs = {int(d): v['min_len']
                 for d, v in info['fpf_localized_by_depth'].items()}
        budgets = [choose_depths_budget(costs, R)
                   for R in [8, 12, 16, 24, 50, 100, 200]]
        out['depth_marker_budget_from_A5'][label] = {
            'target_level': info['level'],
            'min_fpf_len_by_depth': costs,
            'budget_rows': budgets,
            'obstruction_note':
                'RA29 proves no Omega(R) distinct marker depths can '
                'have total word cost O(R) in any fg finite-state '
                'faithful self-similar group at a common target level.',
        }

    # 5. Adversarial sanity: remaining-depth cap versus recorded
    #    localized depth-1 type counts in Route A7 scaling (light
    #    subset; full data in routeA7_scaling.json).
    examples = [
        ('grigorchuk', 6, 5, 10),  # n=6, depth 1 -> r=5, t=10 at R24
        ('basilica', 6, 5, 14),    # t=14 at R12
        ('gs3', 4, 3, 1),          # t=1
        ('bellaterra', 6, 5, 3),   # t=3
    ]
    cap_examples = []
    for fam, n, r, observed_t in examples:
        p = 3 if fam == 'gs3' else 2
        cap = pary_partition_count(p, r)
        cap_examples.append({
            'family': fam, 'target_level': n, 'vertex_depth': 1,
            'remaining_depth_r': r, 'observed_local_types': observed_t,
            'B_p_pr_cap': cap,
            'observed_le_cap': observed_t <= cap,
        })
        assert observed_t <= cap
    out['localized_type_cap_examples'] = cap_examples

    path = os.path.join(ROOT, 'output', 'routeA7_checks.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)
    print('B2 values:', [x['B_exact'] for x in
                         out['pary_partition_caps']['2']])
    print('B3 values:', [x['B_exact'] for x in
                         out['pary_partition_caps']['3']])


if __name__ == '__main__':
    main()
