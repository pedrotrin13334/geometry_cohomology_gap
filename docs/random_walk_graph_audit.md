# Random-walk and affine-orbit audits (2026-12-16)

## Random-walk endpoint entropy across the 26 stage-1 unsaturated atlas examples

Script: `scripts/random_walk_class_audit.py`
JSON: `output/random_walk_class_audit_all26.json`

For each example we built the level-3 permutation group, enumerated
conjugacy classes, and evolved the lazy symmetric walk with step measure
uniform on `{id} ∪ generators ∪ inverses`. The lazy R=8 support equals the
exact ball `B_8` in all 26 examples (non-lazy support is smaller in 20/26,
so the lazy step is needed for a support comparison).

At R=8:
- `H(Y_R) >= log 17 = 2.833213` holds in **20/26** examples.
  The six failures are `a2t4_0c3461efc1`, `a2t4_0bb283416f`,
  `counterex_03_27537034`, `longrun_04_14d9a2ab`,
  `osin_05_7ecf8567`, `counterex_11_f8945264`.
  Minimum `H(Y_R) = 2.278161` (`osin_05_7ecf8567`, `H(Y_R)/8 = 0.28477`).
- Uniform-ball Shannon entropy passed 26/26 and is strictly larger than
  `H(Y_R)` in every example (difference −0.0357 to −1.1010). The natural
  random-walk endpoint measure is more concentrated than the uniform ball
  measure.
- The conjugacy collision bound `log(1/P2_conj) >= log 17` holds in only
  15/26 (minimum `1.95285`, `osin_05_7ecf8567`).
- Endpoint entropy `H_X` is `4.056..6.497` (always above `log 17`), but
  conditional entropy `H(X|Y) = H_X - H_Y` is `1.489..3.593`.
- Sampled commuting probability inside `B_8` (4000 uniform pairs) is
  `0.00175..0.0395`; this is not directly linked to the global identity
  `cp(G) = K(G)/|G|` for a ball.

Conclusion: the naive random-walk endpoint entropy/chain-rule route is
weaker than the uniform-ball Shannon statistic on current data. A
random-walk proof would need a mixing/anti-concentration/entropic-
concentration input or a different stopping measure, not just support growth.

## Affine orbit audit for `longrun_03`

Script: `scripts/affine_orbit_audit_longrun03.py`
JSON: `output/affine_orbit_audit_longrun03.json`

GAP derived series: `41472, 20736, 6912, 1728, 64, 1`. The last nontrivial
derived subgroup `M` has order `64 = C_2^6`; `Q = G/M` has order 648, 14
conjugacy classes; `G` has 37 classes; `B_8` has 8803 elements and meets
36 classes.

For each coset `xM`, intersections of `G`-conjugacy classes with `xM` are
exactly the affine `L`-orbits (`L = π^{-1}(C_Q(π x))`). The distribution of
the largest intersection size per coset over all 648 cosets is:

| max intersection size | cosets |
|---:|---:|
| 24 | 135 |
| 27 | 1 |
| 32 | 270 |
| 36 | 6 |
| 48 | 84 |
| 64 | 152 |

Thus affine orbit sizes reach the full `|M| = 64` on 152 cosets; the linear
`G`-orbit maximum 27 on `M` does not bound affine orbit sizes.

The corrected Lemma 9 Q-class lower bound
`E_cl^G(B) >= sum_D |B_D| / (c_D rho_D)`
evaluated with exact `c_D` and exact `rho_D` gives `5.68326` for
`longrun_03`, far below the actual `E_cl(B_8)=36` and the target `17`.
The inequality is valid but too lossy in the monolithic case.

Refinement (Lemma 10 in the worklog): with `r_z(B)` the number of
`G`-classes meeting `B ∩ z`, each class over `D` meets at most `c_D`
cosets, so
`E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} r_z(B)`.
For `longrun_03` the exact incidence count is `29.64815 > 17`, while the
weaker bound replacing `r_z(B)` by `|B ∩ z| / rho_z` still gives only
`5.68326` (because `rho_z` is constant on a `Q`-class). The incidence
bound certifies this example but uses measured `r_z(B)`; a proof needs an
a priori lower bound on `r_z(B)` or the affine-orbit graph expansion.

## Literature check

- P. Cameron, *Aspects of the commuting graph* (arXiv:2305.07301): exact
  identity `average degree = k(G) - 1` and commuting pairs `= |G| k(G)`.
  Known lower bounds on `k(G)` are logarithmic in `|G|` and global.
- *A survey on conjugacy class graphs of groups* (arXiv:2403.09423):
  graph parameters of class graphs; no ball-level lower bound found.
- Earlier random-walk/automaton references checked in the worklog:
  arXiv:2503.12735, math/0612421, 0802.2837, hal-04152100.
