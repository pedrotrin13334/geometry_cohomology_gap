# Relative entropy T-coset ladder (Lemma 15, 2026-12-16)

Script: `scripts/relative_entropy_tcoset_profile.py`  
Output: `output/relative_entropy_tcoset_profile.json`

## Lemma 15

Let `M` be an abelian normal subgroup of `G`, `D` a quotient `Q=G/M`
conjugacy class, and for a coset `xM` let

`T_x = im(m ↦ x^{-1} m x m^{-1}) ≤ M`.

The group `M` acts on `xM` by the translations `T_x`, and every `T_x`-coset
lies inside one `G`-conjugacy class over `D`. Therefore the affine-orbit
class label `O` is a deterministic function of the `T_x`-coset label `V`:

`H(O|D) = H(V|D) − H(V|O,D)`.

If `qmax_D` is the maximum number of `T_x`-cosets in a `G`-class
intersection over `D`, then `H(V|O,D) ≤ log qmax_D`, so

`H(Y) ≥ H(D) + H(V|D) − Σ_D P(D) log qmax_D`.

## Computed profiles

| example | `H(Y)` | `H(D)` | `H(V|D)` | `H(V|O,D)` | avg `log qmax` | lower bound |
|---|---:|---:|---:|---:|---:|---:|
| longrun_03 | 2.9583 | 2.3632 | 0.8384 | 0.2433 | 0.5043 | **2.6972** |
| longrun_04 | 3.0443 | 2.3749 | 1.0018 | 0.3324 | 0.4786 | **2.8982** |
| counterex_03 | 2.9627 | 1.4367 | 1.8153 | 0.2893 | 0.3997 | **2.8522** |
| 35172bffeb7b | 2.9627 | 1.4367 | 1.8153 | 0.2893 | 0.3997 | **2.8522** |
| 904f3ce2e274 | 3.0977 | 1.4535 | 1.9335 | 0.2893 | 0.4101 | **2.9769** |

`log17 = 2.8332`. The crude entropy-ladder bound certifies 4/5 examples
and misses `longrun_03` by `0.136`; the exact residual `H(V|O,D)=0.2433`
is much smaller than the crude `log qmax` bound `0.5043`, so tightening
the within-orbit entropy bound (or lower-bounding `H(V|D)` via ball
convolution) is the concrete next step.

In every tested example `H(O|D,V)=0` and the consistency count `V→O` is 0,
confirming Lemma 15 empirically.
