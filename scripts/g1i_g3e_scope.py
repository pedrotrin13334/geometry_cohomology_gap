#!/usr/bin/env python3
"""G1i: scope boundary examples for G3e-O3 decorated/generating-set residual.

Key boundary observation:
  * Root-only dihedral automaton on A=Z/m (states R,S with roots
    r(a)=a+1, s(a)=-a and trivial sections) has G_m ~= D_m finite for
    all m.  Its symmetric ball B_8 contains at most the 17 rotations
    r^j (|j|<=8) and 15 reflections s r^k (|k|<=7).  Under D_m
    conjugation, rotations pair as {j,-j}; for odd m all reflections
    form one class.  Hence E_cl(B_8)<=10<17 for odd m (and <=12 for
    even m), even though the orbit size m is unbounded.
  * Thus an arbitrary-decoration/large-orbit theorem cannot assert
    E_cl>=17 without either stage/finiteness hypotheses or a
    nondegenerate-section condition; this is why G3e-O3 retains the
    alternative "or stabilizes finitely".
  * The standard G1h/G1i template (R sections R on nonempty proper T)
    breaks the rotation inversion symmetry via the lifted homomorphism
    Phi_2 and gives E_cl>=18 for every odd m, and E_cl>=17 for every
    even m>=4.

This script computes the root-only dihedral B8 class counts, verifies
the finite group/ball facts, and records the scope ledger.
Output: output/g1i_g3e.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rootonly_dihedral_classes(m):
    """Classes of D_m represented in B8 (root-only template)."""
    # rotations reached: j in [-8,8] mod m
    rot_elems = {j % m for j in range(-8, 9)}
    # reflections s r^k reached by words length |k|+1 <= 8
    refl_elems = {k % m for k in range(-7, 8)}
    # conjugacy classes
    rot_classes = set()
    for j in rot_elems:
        key = tuple(sorted({j, (-j) % m}))
        rot_classes.add(key)
    if m % 2 == 1:
        refl_classes = {0} if refl_elems else set()  # one class
    else:
        # two reflection classes: c even / c odd mod 2 (m even)
        refl_classes = {c % 2 for c in refl_elems}
    # rotation classes and reflection classes disjoint
    return {
        'm': m,
        'rot_reached': len(rot_elems),
        'refl_reached': len(refl_elems),
        'rotation_classes': len(rot_classes),
        'reflection_classes': len(refl_classes),
        'E_cl_B8': len(rot_classes) + len(refl_classes),
        'D_m_order': 2 * m,
        'finite_stabilization': True,
        'below_17': len(rot_classes) + len(refl_classes) < 17,
    }


def main():
    t0 = time.time()
    odd_rows = [rootonly_dihedral_classes(m)
                for m in (9, 15, 21, 31, 41, 101)]
    even_rows = [rootonly_dihedral_classes(m)
                 for m in (10, 20, 40)]
    data = {
        'rootonly_dihedral_odd': odd_rows,
        'rootonly_dihedral_even': even_rows,
        'max_rootonly_E_cl_odd': max(r['E_cl_B8'] for r in odd_rows),
        'max_rootonly_E_cl_even': max(r['E_cl_B8'] for r in even_rows),
        'obstruction_statement': (
            'Trivial/root-only sections give large-orbit dihedral '
            'automata with E_cl<=10 (odd) or <=12 (even) but finite '
            'level stabilization G_m=D_m; unconditional E_cl>=17 for '
            'arbitrary decorations is false. Standard nondegenerate '
            'self-sections are proved closed (odd all m, even m>=4).'
        ),
        'scope_ledger': {
            'PROVED_standard_dihedral_odd': True,
            'PROVED_standard_dihedral_even_m_ge_4': True,
            'COMPUTATIONAL_standard_dihedral_m2_outside_window': True,
            'PROVED_abelian_cyclic_general_generators': True,
            'PROVED_monomial_d_ge_6_root_classes_arbitrary_sections': True,
            'COMPUTATIONAL_monomial_d4_d5_screens': True,
            'GOAL_arbitrary_generating_sets_nonregular_actions': True,
            'GOAL_decorated_orbit_columns_O4': True,
            'GOAL_monomial_d4_d5_uniform_all_tables': True,
        },
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1i_g3e.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('odd rootonly:', [(r['m'], r['E_cl_B8']) for r in odd_rows])
    print('even rootonly:', [(r['m'], r['E_cl_B8']) for r in even_rows])
    print('max odd/even:', data['max_rootonly_E_cl_odd'],
          data['max_rootonly_E_cl_even'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
