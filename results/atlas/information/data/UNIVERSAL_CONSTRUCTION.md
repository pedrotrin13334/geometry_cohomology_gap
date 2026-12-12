# A universal extension construction and its fitted inverse

The construction is the blueprint behind the class-information
sandwich. An object `U(n, x, y)` is an extension

    1 -> N -> G -> Q -> 1

with `n = log2 |G|`, `x = log2 k(N)` and `y = log2 |A|`, where
`A = Im(G -> Aut(N))`. The maximal-merging section is
`k(G) = k(N)/|A|`, so

    alpha = (x - y) / n,    iota = y / n.

The inverse is

    n = f(alpha, iota, q),
    y = iota n,
    x = min((alpha + iota) n, n).

The cap `x <= n` is the feasibility condition `k(N) <= |N| <= |G|`.
When the raw value exceeds `n`, the kernel is abelian and the
target class count lies above the orbit bound, which the
sandwich still allows.

## Fit

| model | features | R^2 | LOO RMSE | LOO MAE |
|---|---|---|---|---|
| linear | 4 | 0.618 | 8.321 | 4.460 |
| quadratic | 10 | 0.851 | 7.938 | 2.899 |
| log-linear | 4 | 0.724 | 6.882 | 1.833 |
| log-quadratic (primary) | 10 | 0.881 | 6.708 | 1.807 |

The log-quadratic fit also has R^2 0.956 on the
log-order scale. The log model is used for the inverse because
it keeps the predicted order positive under extrapolation.

Log-quadratic coefficients for `log2(log2 |G|)`:

| term | coefficient |
|---|---|
| intercept | 9.202 |
| alpha | -15.975 |
| iota | -3.748 |
| q | 0.957 |
| alpha^2 | 6.323 |
| iota^2 | 1.726 |
| q^2 | -13.175 |
| alpha*iota | 7.085 |
| alpha*q | 9.476 |
| iota*q | -2.307 |

Per-tier mean absolute error of the quadratic fit:

| tier | families | mean absolute error |
|---|---|---|
| 1 | 65 | 0.417 |
| 2 | 13 | 0.372 |
| 3 | 3 | 15.612 |
| 4 | 1 | 51.624 |
| 5 | 5 | 2.765 |
| 6 | 1 | 14.749 |

## The inverse

| query | point | n | x raw | x | y | log2 k(G) | feasible | nearest family |
|---|---|---|---|---|---|---|---|---|
| channel-rich | (0.20, 0.26, 0.12) | 59.848 | 27.111 | 27.111 | 15.441 | 11.670 | 1 | growing_rank_A5 |
| alpha-rich | (0.80, 0.20, 0.28) | 4.439 | 4.439 | 4.439 | 0.888 | 3.551 | 1 | a4b_742f520864 |
| branch | (0.56, 0.38, 0.30) | 8.011 | 7.530 | 7.530 | 3.044 | 4.486 | 1 | gs3 |
| low-volume | (0.20, 0.15, 0.05) | 65.872 | 23.055 | 23.055 | 9.881 | 13.174 | 1 | A6_tower |
| extrapolate: high iota | (0.30, 0.60, 0.10) | 26.656 | 23.991 | 23.991 | 15.994 | 7.997 | 1 | growing_rank_A5 |
| extrapolate: high alpha | (0.90, 0.05, 0.60) | 1.946 | 1.849 | 1.849 | 0.097 | 1.752 | 1 | a4b_aaf209b8b6 |
| extrapolate: centre | (0.50, 0.50, 0.50) | 4.290 | 4.290 | 4.290 | 2.145 | 2.145 | 1 | basilica |
| infeasible cap | (0.95, 0.15, 0.30) | 3.776 | 4.153 | 3.776 | 0.566 | 3.587 | 0 | a4b_a052a5ce47 |

## What the construction does

* It turns any point in the manifold into a structural
  blueprint: a group order, a kernel class count and an action
  image size.
* The primary log-quadratic fit has R^2 0.881 on the
  order and LOO RMSE 6.708 bits, with MAE
  1.807 bits.
* The blueprint is not an existence theorem. It gives the
  parameters a group at that point must have. To instantiate
  it, use the nearest atlas family or a small group with the
  same profile.
* The q axis enters the fit as an input. The construction does
  not predict q from the structural parameters. q remains an
  independent coordinate.

## Extrapolation

The extrapolation rows are points outside the dense part of the
campaign. The blueprint assigns them a predicted order, kernel
class count and action size. These are the extrapolated inverse
values. They are only as reliable as the response surface, so
the reliable use is to compare neighbouring points, not to
quote a single extrapolated group.

## Caveats

* The fit is on 88 family mean profiles. The campaign is
  unbalanced, with 65 of the 88 families in tier 1.
* The maximal-merging section is a choice, not a theorem.
  Other sections of the same fibre are possible.
* The feasibility cap uses `k(N) <= |N|`, but the existence of
  an action of the required size is not checked.
* The q axis is an input, not an output.

The tables are `universal_construction` and
`universal_inverse_demos`.
