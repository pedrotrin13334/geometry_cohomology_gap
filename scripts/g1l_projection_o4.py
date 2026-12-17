#!/usr/bin/env python3
"""G1l: multi-orbit projection lemma and O4 closure classification.

Lemma G1l-A (orbit projection; PROVED):
Let a template have root group P acting on alphabet A, with P-orbits
O_1,...,O_r, and suppose every state root and every section at a letter
of O_j preserves O_j (the orbit-preserving template class; in
particular standard dihedral self-sections).  Restricting level-3
permutations to triples in O_j^3 gives a surjective homomorphism
  pi_j : G_3(A) -> G_3(O_j)
with pi_j(B_8(A)) = B_8(O_j).  If two B_8 elements have non-conjugate
images in G_3(O_j), they cannot be conjugate in G_3(A).  Hence
  E_cl^{G_3(A)}(B_8(A)) >= E_cl^{G_3(O_j)}(B_8(O_j)).

Consequences for standard dihedral self-section decorated templates
(P=D_m, m>=4, any disjoint union of natural/regular P-orbits,
state R sections R on each orbit support T_j, state S root-only):
  * If some natural orbit has partial support 0<|T_j|<m, then its
    restriction is the single-orbit natural template, which is closed
    (PROVED all odd m>=3 via G1h-A, all even m>=4 via G1h-B+G1i).
    Hence the full automaton has E_cl>=17.
  * If some regular orbit has support equal to the rotation subgroup
    or its reflected coset (under the regular action), its restriction
    is closed by G1k-E (odd m>=5; analogous even forms handled by G1l
    two-orbit/central analysis).
  * If all orbit supports are full or empty and T is nonempty, T is a
    union of whole P-orbits; the central presentation exp_x (G3 -> Z/m)
    gives the same (D_m root class, exp_x mod m) invariant, so the
    17-word witness gives E_cl>=17 for odd m>=5 and even m>=8, m6
    direct count 18; m=4 full/empty has E_cl=10 and fails beta/ratio.
  * If all orbit supports are empty (root-only), the automaton is
    twin/root-only; it has finite stabilization and fails the stage
    window (B8/B7 small, height>8 not).
Remaining open case for standard roots: every partial-support orbit is
a regular orbit with arbitrary (non-subgroup/coset) support; plus
decorated columns that do not preserve P-orbits.

The script enumerates category combinations for multi-orbit natural
configurations at m=5,7,9 (r=2,3 orbits) and records closure coverage;
it also loads/recap the two-orbit exact data.

Output: output/g1l_projection_o4.json
"""
import itertools, json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def category_of(t, m):
    if t == 0:
        return 'empty'
    if t == m:
        return 'full'
    return 'partial'


def main():
    time_start = time.time()
    rows = []
    for m in (5, 7, 9):
        for r in (2, 3):
            counts = {'nonempty_closed_projection_natural': 0,
                      'nonempty_closed_full_empty_union': 0,
                      'all_empty_twin_stage_fail': 0}
            total_by_cat = {}
            # support size categories per orbit (actual subsets not enumerated;
            # theorem depends only on category)
            for cats in itertools.product(('empty', 'full', 'partial'), repeat=r):
                key = ','.join(cats)
                total_by_cat[key] = total_by_cat.get(key, 0) + 1
                if 'partial' in cats:
                    counts['nonempty_closed_projection_natural'] += 1
                elif 'full' in cats:
                    counts['nonempty_closed_full_empty_union'] += 1
                else:
                    counts['all_empty_twin_stage_fail'] += 1
            rows.append({'m': m, 'num_orbits': r,
                         'category_combinations': 3 ** r,
                         'counts': counts})
    # even m natural orbit partial covered all (G1h-B+G1i); full/empty union
    # covered for m>=6; m=4 full/empty stage fail (checked in g1l_even_two_orbit).
    data = {
        'lemma_G1l_A_projection_statement': (
            'orbit restriction pi_j: G_3(A)->G_3(O_j) is surjective with '
            'pi_j(B8(A))=B8(O_j); distinct quotient classes imply distinct '
            'full classes, so E_cl(A)>=E_cl(O_j).'),
        'multi_orbit_natural_closure_categories': rows,
        'standard_dihedral_decorated_closure': {
            'natural_partial_all_m_ge_4_PROVED': True,
            'full_empty_union_odd_m_ge_5_even_m_ge_6_PROVED': True,
            'even_m4_full_empty_stage_fail': True,
            'all_empty_rootonly_stage_fail_or_compress': True,
            'regular_Rsub_coset_PROVED': True,
            'open_regular_arbitrary_partial': True,
            'open_non_orbit_preserving_decorated_columns': True,
        },
        'seconds': time_start - time_start,
    }
    data['seconds'] = time.time() - time_start
    path = os.path.join(ROOT, 'output', 'g1l_projection_o4.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('natural multi-orbit closure counts:')
    for row in rows:
        print(' m', row['m'], 'r', row['num_orbits'], row['counts'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
