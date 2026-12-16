# Ball-side affine-orbit incidence audit (2026-12-16)

Script: `scripts/ball_affine_orbit_incidence_audit.py`
Output: `output/ball_affine_orbit_incidence_audit.json`

## Lemma 13 (valid incidence bound)

For a quotient class `D` with `c_D` cosets and affine orbit sizes
`s_1 ≥ … ≥ s_r` (from Lemma 11), define for each coset `z ∈ D`:
`k_z = min{k : Σ_{i≤k} s_i ≥ |B ∩ z|}`.

Each `G`-class over `D` can meet at most `c_D` cosets, so

`E_D(B) ≥ ceil( (Σ_{z∈D} k_z) / c_D )`.

## Longrun_03 computation

- `B_8` meets 633 of 648 cosets; max `|B_8 ∩ z| = 28 < |M| = 64`; no coset
  is fully contained in `B_8`.
- Because all coset intersections satisfy `|B_8 ∩ z| ≤` the largest affine
  orbit size, one has `k_z = 1` for every met coset.
- Therefore the bound gives `E_D(B) ≥ 1` for each of the 14 quotient
  classes: total bound **14 < 17**. So this incidence refinement is valid
  but too weak to certify the target.

## Strengthening: single-coset orbit-hit bound

Every `G`-class over a quotient class `D` intersects every coset `z` in
`D`. Thus in a fixed coset `z`, distinct affine `L`-orbits hit by `B ∩ z`
are distinct `G`-classes over `D`:

`E_D(B) ≥ max_{z∈D} o_z(B)`.

Weaker but linear-algebraic version: with `t_z(B)` the number of distinct
`T_h`-cosets of `M` hit by `B ∩ z` and `m_V` the largest `C_H(h)`-orbit on
`M/T_h`,

`E_D(B) ≥ max_z ceil(t_z(B)/m_V)`.

Computed for `longrun_03`:

- old sum-incidence bound: **14**;
- single-coset affine orbit hits: **36** (equals actual `E_cl(B_8)=36`);
- `T_h`-coset occupancy bound: **22 > 17** (uses only `T_h` linear algebra
  and ball `M`-coordinates, no class enumeration).

For every non-identity quotient class, some ball coset hits all `r_h`
classes; the identity class hits 3 of 4 linear orbits, explaining the
single missing class (36/37). The remaining universal gap is proving a
priori lower bounds on `t_z(B)` or `o_z(B)` from the automaton structure.

## Longrun_04 check

Output: `output/ball_affine_orbit_incidence_audit_longrun04.json`

- `B_8` size 14499, meets all 648 cosets, max `|B∩z|=32`, no full cosets.
- Old sum-incidence bound: **19 ≥17**.
- Single-coset affine orbit hit bound: **38 = actual E_cl(B_8)**.
- `T_h`-coset occupancy bound: **30 ≥17**.

So both longrun_03 and longrun_04 are certified by the corrected
single-coset/`T_h`-coset bounds (22 and 30 respectively), though the bounds
still require per-example computation of ball `M`-coordinates.

## Literature check (semidirect/affine class numbers)

- For `G=HV` with abelian normal `V` and complement `H`, Clifford theory
  gives `k(HV) = Σ k(C_H(v_i))` over orbit representatives; a simple lower
  bound is `k(HV) ≥ k(H) + n(H,V) − 1`, where `n(H,V)` is the number of
  `H`-orbits on `V` (arXiv:2310.09459).
- Coprime orbit bounds `k(HV) ≥ k(H)+(|V|−1)/|H|`, the `k(GV)` theorem,
  and lower bounds `k(GV) ≥ 2n, 3n, 5n` for `p=2,3,≥5`
  (Gao–Yang 2024; Héthelyi–Horváth–Keller–Maróti).
- For longrun_03, `k(H)=14`, `n(H,M)=4` (linear orbits `1,9,27,27`), so
  the simple literature inequality gives `k(G) ≥ 17`; Lemma 12 gives
  `25`; actual `K(G)=37`. These are total-group bounds, not ball-restricted
  `E_cl(B_8)` bounds.


## Counterex_03/11 (M=C9^3, Z/9 coordinates)

Script: `scripts/ball_affine_orbit_incidence_audit_p3.py`
Outputs: `output/ball_affine_orbit_incidence_audit_counterex03.json`,
`output/ball_affine_orbit_incidence_audit_counterex11.json`.

For both `counterex_03` and `counterex_11`:
- `M` is abelian `C9^3` (order 729, exponent 9, invariants `[9,9,9]`);
- `sum r_h = 67 = actual K(G)`;
- `B_8` size 1137, meets all 24 cosets, max `|B∩z|=63`, no full cosets;
- old sum-incidence bound: 7;
- single-coset affine orbit hits: **27 = actual E_cl(B_8)**;
- `T_h`-coset occupancy bound: **23 > 17**.

Coset-coordinate bug fix: ball elements in non-representative cosets are
now conjugated back by the tracked conjugator before applying `h^{-1}`;
this changed longrun_03's `T_h`-coset bound from the previously reported
26 to **22** (still >17) and leaves all conclusions valid.
