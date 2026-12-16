# Lemma 13' generic/non-split audit (2026-12-16)

Script: `scripts/lemma13_generic_nonsplit_audit.py`  
Output: `output/lemma13_generic_nonsplit_audit.json`

## Remaining five wreath-invariant failure cores

These are the remaining cores after the two `C9^3 ⋊ Q` cases already handled.
GAP derived-series checks:

| core | order G | derived series | M | invariants | M exponent/rank | non-split? |
|---|---:|---|---:|---|---|---|
| 904f3ce2e274 | 17496 | 17496,8748,2916,729,1 | 729 | C9^3 | 9 / 3 | splits (complement 24) |
| 6ac5a1bccf03 | 4374 | 4374,2187,81,1 | 81 | C9^2 | 9 / 2 | non-split |
| cb2754f581ed | 4374 | 4374,2187,243,3,1 | 3 | C3 | 3 / 1 | non-split |
| 1d264d4bba99 | 39366 | 39366,19683,2187,27,1 | 27 | C3^3 | 3 / 3 | non-split |
| db3a93a40507 | 39366 | 39366,19683,2187,27,1 | 27 | C3^3 | 3 / 3 | non-split |

So four of the five are non-split extensions; the split-extension formula
alone did not apply. We used the general abelian-normal version of Lemma 13':
for each coset `xM`, M acts by translations
`T_x = im(m ↦ x^{-1} m x m^{-1}) <= M`; affine orbits over the quotient
class are unions of `T_x`-cosets. With `qmax = max orbit size in a coset /
|T_x|` and `t_z` = number of `T_x`-cosets of `M` hit by `B_8∩z`:

`E_D(B) >= max_z ceil(t_z / qmax)`

(and the exact single-coset class-hit bound `max_z o_z(B)` is the sharper
oracle).

Results:

| core | actual E_cl(B8) | single-coset bound | T-coset bound |
|---|---:|---:|---:|
| 904f3ce2e274 | 29 | 29 | 25 |
| 6ac5a1bccf03 | 31 | 31 | 29 |
| cb2754f581ed | 30 | 28 | 28 |
| 1d264d4bba99 | 28 | 28 | 27 |
| db3a93a40507 | 28 | 28 | 27 |

All five are certified `>=17` even by the T-coset bound; all five have
`single/T >= 25`. Together with the two `C9^3 ⋊ Q` cores handled earlier,
**all seven stage-1 wreath-invariant failure cores are now certified by
Lemma 13'**.

The caveat remains: these per-example bounds still use exact class data to
compute `qmax`/single-coset hits; the open problem is deriving `t_z` and
`qmax` a priori from the ball/automaton structure.
