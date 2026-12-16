# Relative conjugacy-entropy profile of the ball (2026-12-16)

Script: `scripts/relative_conjugacy_entropy_profile.py`  
Output: `output/relative_conjugacy_entropy_profile.json`

## Formal object

For `X` uniform on `B_R` in a finite quotient `G`, let:

- `Y = [X]_G` be the `G`-conjugacy class of `X`;
- `D = class_Q(πX)` be the quotient `Q=G/M` conjugacy class;
- `C = πX` be the quotient coset/element.

Because `Y` determines `D`, the chain rule is exact:

`H(Y) = H(D) + H(Y | D)`.

Also, conditioning on cosets gives:

`H(Y) = H(C) + H(Y | C) − H(C | Y)`,
`H(Y | D) = H(C | D) + H(Y | C,D) − H(C | Y,D)`.

In a split extension `G = M ⋊ H` with `M` abelian, the conditional class
information `H(Y | D)` is the entropy of the `C_H(h)`-orbit label on
`M/T_h` for the ball measure transported to a representative coset. Thus
the target `H(Y) ≥ log 17` is a **relative entropy inequality** across the
chief-factor tower: quotient-class entropy plus conditional affine-orbit
entropy.

## Computed profiles (uniform `B_8`)

| example | `H(Y)` | `H(D)` | `H(Y|D)` | `H(C)` | `H(Y|C)` | `H(C|Y)` | `H(C|D)` | `H(Y|DC)` | `H(C|DY)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| longrun_03 | 2.9583 | 2.3632 | 0.5951 | 6.3835 | 0.4746 | 3.8999 | 4.0203 | 0.4746 | 3.8999 |
| longrun_04 | 3.0443 | 2.3749 | 0.6694 | 6.4558 | 0.6445 | 4.0560 | 4.0809 | 0.6445 | 4.0560 |
| counterex_03 | 2.9627 | 1.4367 | 1.5260 | 3.1541 | 1.5155 | 1.7069 | 1.7175 | 1.5155 | 1.7069 |
| counterex_11 | 2.9627 | 1.4367 | 1.5260 | 3.1541 | 1.5155 | 1.7069 | 1.7175 | 1.5155 | 1.7069 |
| 35172bffeb7b | 2.9627 | 1.4367 | 1.5260 | 3.1541 | 1.5155 | 1.7069 | 1.7175 | 1.5155 | 1.7069 |
| dcd13be98ecf | 2.9627 | 1.4367 | 1.5260 | 3.1541 | 1.5155 | 1.7069 | 1.7175 | 1.5155 | 1.7069 |

All six satisfy `H(Y) > log 17 = 2.8332`.

## Reading the profile

- The quotient-class entropy `H(D)` alone is below `log17` in all cases
  (1.44–2.37), so the conditional affine-orbit contribution `H(Y|D)` is
  essential.
- The quotient coset entropy `H(C)` is large for the `C_2^6` cases
  (6.38–6.46) and moderate for the `C_9^3` cases (3.15), while the class
  uncertainty about the coset `H(C|Y)` is also large: classes spread over
  many cosets.
- For `longrun_03/04`, `H(Y|D)` is small (0.595/0.669) but still pushes
  `H(D)` above the threshold; for `C_9^3` cases `H(Y|D)=1.526` does most of
  the work.
- The `35172bffeb7b` and `dcd13be98ecf` profiles are identical to the
  `counterex_03/11` profiles; both are also certified by the Lemma 13′
  single-coset/T-coset bounds (single 27, T-coset 23).

## Glued target

Prove a relative-entropy chain rule along the chief series:

`H(Y_G) ≥ Σ_{chief factors M_i} (contribution of ball image in G/M_i
                         + conditional orbit entropy in M_i)`.

Every existing bound is a shadow of one term: quotient monotonicity controls
`H(D)`, Lemma 11–13′ controls support/occupancy of affine orbits in
`M_i/T`, small `g3` controls the top-level generator action, and the
Kneser/sumset route is an attempt (currently too weak) to lower-bound the
ball conditional entropy inside the abelian layer.
