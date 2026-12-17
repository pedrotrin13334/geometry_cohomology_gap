#!/usr/bin/env python3
"""Route A3 finite-group audit (uses GAP SmallGroups + Bellaterra levels).

Verifies:
  - p-group derived-length bound  dl(H) <= 1 + floor(log2(log_p |H|))
    on all SmallGroups p-groups of order <=256 (p=2) and <=729 (p=3);
  - Bellaterra level quotient order bits and derived lengths (n<=12),
    testing log order linear vs dl growth;
  - regular-action cycle-type counts (#distinct element orders) for
    small p-groups, documenting small-type/high-derived-length examples.
Writes output/routeA3_finite_group_audit.json.
"""
import json, math, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GAP_SCRIPT = r'''
for p in [2,3] do
  for e in [1..9] do
    ord := p^e;
    if ord > 729 then continue; fi;
    if p = 2 and ord > 256 then continue; fi;
    n := NumberSmallGroups(ord);
    maxdl := 0; ex := [];
    for i in [1..n] do
      g := SmallGroup(ord,i);
      dl := DerivedLength(g);
      if dl > maxdl then
        maxdl := dl;
        ex := [[i, dl, Length(MinimalGeneratingSet(g))]];
      fi;
    od;
    Print("RA3|PG|", p, "|", ord, "|", n, "|", maxdl, "|", ex, "\n");
  od;
od;

# exponent-3 small groups: max derived length and distinct-order counts
for e in [1..6] do
  ord := 3^e;
  n := NumberSmallGroups(ord);
  maxdl3 := 0; ex3 := [];
  for i in [1..n] do
    g := SmallGroup(ord,i);
    if Exponent(g) = 3 then
      dl := DerivedLength(g);
      if dl > maxdl3 then maxdl3 := dl; ex3 := [i, dl]; fi;
    fi;
  od;
  Print("RA3|EXP3|", ord, "|", n, "|", maxdl3, "|", ex3, "\n");
od;

# regular-action type counts = number of distinct element orders
for p in [2,3] do
  for e in [1..7] do
    ord := p^e;
    if ord > 128 then continue; fi;
    n := NumberSmallGroups(ord);
    bestdl := 0; bestord := 99; bestid := 0; bestrank := 0;
    for i in [1..n] do
      g := SmallGroup(ord,i);
      dl := DerivedLength(g);
      if dl >= 2 then
        no := Length(Set(List(Elements(g), Order)));
        if dl > bestdl or (dl = bestdl and no < bestord) then
          bestdl := dl; bestord := no; bestid := i;
          bestrank := Length(MinimalGeneratingSet(g));
        fi;
      fi;
    od;
    Print("RA3|REG|", p, "|", ord, "|", bestid, "|", bestdl, "|", bestord,
          "|", bestrank, "\n");
  od;
od;

rec_sig := [ [2,1], [1,2], [1,2] ];
rec_sec := [ [3,3], [1,2], [2,1] ];
level_perm := function(s, lev)
  local M, sig, secs, res, i, j, sp, w;
  if lev = 0 then return [1]; fi;
  M := 2^(lev-1); sig := rec_sig[s]; secs := rec_sec[s]; res := [];
  for i in [1..2] do
    j := sig[i];
    if secs[i] = 0 then sp := [1..M]; else sp := level_perm(secs[i], lev-1); fi;
    for w in [1..M] do res[i*M - M + w] := (j-1)*M + sp[w]; od;
  od;
  return res;
end;
for n in [1..12] do
  gens := [PermList(level_perm(1,n)), PermList(level_perm(2,n)),
           PermList(level_perm(3,n))];
  g := Group(gens);
  Print("RA3|BELL|", n, "|", LogInt(Size(g),2), "|", DerivedLength(g), "\n");
od;
QUIT;
'''


def run_gap():
    try:
        proc = subprocess.run(['gap', '-q'], input=GAP_SCRIPT,
                              capture_output=True, text=True, timeout=300)
    except FileNotFoundError:
        return None, 'gap not found'
    except subprocess.TimeoutExpired:
        return None, 'gap timeout'
    lines = [l for l in proc.stdout.splitlines() if l.startswith('RA3|')]
    return lines, None


def parse(lines):
    pg = []
    exp3 = []
    reg = []
    bell = []
    for line in lines:
        parts = line.split('|')
        tag = parts[1]
        if tag == 'PG':
            p, ordv, ng, maxdl = int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])
            bound = 1 + int(math.floor(math.log2(math.log(ordv, p))))
            pg.append({
                'p': p, 'order': ordv, 'num_small_groups': ng,
                'max_derived_length': maxdl,
                'bound_1_plus_floor_log2_log_p_order': bound,
                'violates_bound': maxdl > bound,
                'example_raw': parts[6],
            })
        elif tag == 'EXP3':
            exp3.append({
                'order': int(parts[2]), 'num_small_groups': int(parts[3]),
                'max_derived_length_exponent3': int(parts[4]),
                'example_raw': parts[5],
            })
        elif tag == 'REG':
            reg.append({
                'p': int(parts[2]), 'order': int(parts[3]),
                'small_group_id': int(parts[4]),
                'derived_length': int(parts[5]),
                'distinct_element_orders_regular_cycle_types': int(parts[6]),
                'minimal_generators': int(parts[7]),
            })
        elif tag == 'BELL':
            n, bits, dl = int(parts[2]), int(parts[3]), int(parts[4])
            bell.append({
                'level': n, 'order_bits': bits, 'derived_length': dl,
                'bound_1_plus_floor_log2_bits': 1 + int(math.floor(math.log2(bits))),
                'bits_minus_3n_minus5': bits - (3 * n - 5),
            })
    return pg, exp3, reg, bell


def main():
    lines, err = run_gap()
    result = {}
    if err:
        result['gap_error'] = err
    else:
        pg, exp3, reg, bell = parse(lines)
        result['pgroup_derived_bound_checks'] = pg
        result['exponent3_small_groups'] = exp3
        result['regular_action_small_orders'] = reg
        result['bellaterra_levels'] = bell
        result['bellaterra_bits_pattern'] = {
            'levels': [r['level'] for r in bell],
            'order_bits': [r['order_bits'] for r in bell],
            'derived_lengths': [r['derived_length'] for r in bell],
            'exact_bits_equals_3n_minus5_for_n_ge_4':
                all(r['bits_minus_3n_minus5'] == 0 for r in bell if r['level'] >= 4),
            'note': 'if order bits stay O(n), dl <= 1+log2(bits) = O(log n); '
                    'the extrapolated sqrt(n) growth is incompatible with '
                    'an O(n) bit bound',
        }
    p = os.path.join(ROOT, 'output', 'routeA3_finite_group_audit.json')
    with open(p, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', p)


if __name__ == '__main__':
    main()
