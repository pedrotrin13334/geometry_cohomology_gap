# Operator-algebraic bridge

## The two states

Nekrashevych's Cuntz-Pimsner algebra `O_(G,X)` carries the gauge
dynamics. Laca, Raeburn, Ramagge and Whittaker prove that the
critical inverse temperature is `beta_c = log|X|`, that there are no
KMS states below it, and that at and above it the KMS states are
controlled by traces on `C*(G)`. For contracting actions, including
the Grigorchuk and Basilica actions, there is a unique critical KMS
state. Yoshida identifies it with the Bernoulli state under a
genericity hypothesis that contractivity supplies. For the
Grigorchuk group the GNS von Neumann algebra is an AFD factor of
type III_{1/2}.

The Laplacian Gibbs state `rho_n(theta)` is a state on the matrix
algebra of level `n`. The KMS state restricts to a probability
measure on `X^n`, so the relevant comparison is the position
diagonal of `rho_n(theta)`.

## The Grigorchuk comparison

| level | vertices | D(uniform diagonal || Bernoulli) | D(skew diagonal || Bernoulli) | Gibbs deformation (bits) |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0.000000 | 0.000000 | 0.038007 |
| 2 | 4 | 0.024566 | 0.011885 | 0.048359 |
| 3 | 8 | 0.021323 | 0.010397 | 0.052819 |
| 4 | 16 | 0.013402 | 0.006481 | 0.054851 |
| 5 | 32 | 0.007459 | 0.003585 | 0.055790 |
| 6 | 64 | 0.003929 | 0.001882 | 0.056236 |
| 7 | 128 | 0.002016 | 0.000964 | 0.056452 |
| 8 | 256 | 0.001021 | 0.000488 | 0.056558 |
| 9 | 512 | 0.000514 | 0.000245 | 0.056611 |
| 10 | 1024 | 0.000258 | 0.000123 | 0.056637 |

The diagonal deviation from the Bernoulli measure falls by roughly
one half at each level, from 0.0246 bits at level 2 to 0.000258 bits
at level 10. This is consistent with the diagonal restriction of the
Gibbs state converging to the Bernoulli KMS state.

The last column is the Gibbs information of the strict bits vector.
It is the density-matrix relative entropy between the skew and
uniform Gibbs states. It is not the distance to the Bernoulli
state, and it does not decay. It measures a finite-level deformation
inside the matrix algebra.

The honest comparison is therefore: the finite-level Gibbs state is
not the KMS state, but its diagonal shadow approaches the Bernoulli
KMS state. The KMS state is the correct boundary object. The Gibbs
bits measure a different, level-wise deformation.

## Which axes are C*-algebraic

* The cloud axis is C*-algebraic at each finite level. The
  centralizer spectrum is read from the dimensions of the irreducible
  representations of `C*(G_n)`.
* The extension axis is not C*-algebraic. `C4` and `V4` have the same
  C*-algebra `C^4` and the same cloud data, but the extension
  `1 -> C2 -> G -> C2 -> 1` is nonsplit for `C4` and split for `V4`.
  The cocycle defect is 2 and 1 respectively.
* The Gibbs axis is action-theoretic. It depends on the generating
  set and the level action. Its diagonal limit is the KMS/Bernoulli
  state, but the heat capacity and the Gibbs bits are not invariants
  of `C*(G)`.

The strict bits order is a finite-level action-theoretic order, not
a C*-algebraic invariant.

## Groupoid homology and K-theory

Miller and Steinberg prove long exact sequences for the homology of
Nekrashevych's groupoid and the K-theory of `O_(G,X)`. The maps are

`Phi_n = sum_{x in T} H_n(sigma_x) o tr^G_{G_x}`,

with the analogous formula in K-theory. The transfer is along the
finite-index stabilizer `G_x` and the virtual endomorphism is
`sigma_x(g) = g|_x`.

For the Grigorchuk group:

| n | H_n |
|---:|---|
| 0 | 0 |
| 1 | (Z/2)^0 |
| 2 | (Z/2)^1 |
| 3 | (Z/2)^2 |
| 4 | (Z/2)^1 |
| 5 | (Z/2)^2 |
| 6 | (Z/2)^3 |
| 7 | (Z/2)^2 |
| 8 | (Z/2)^3 |
| 9 | (Z/2)^4 |

`K_0` and `K_1` of the Nekrashevych algebra are both `Z`.

The level-kernel dictionary connects this sequence to the extension
site. The level kernel is

`K_n = intersection_{|v|=n} G_v`,

the intersection of the domains of the virtual endomorphisms. For a
level-transitive action the index is `[G:G_v] = |X|^n`. The Grigorchuk
action is level-transitive at the computed levels 1 to 6,
so the transfer indices are `2^n`.

The extension class is invisible to K-theory. `C4` and `V4` both
have `K_0 = Z^4`, but different extension classes. This is why the
extension coordinate is combinatorial rather than K-theoretic.

## Ledger

* O3.1 is satisfied by the Grigorchuk KMS comparison.
* O3.2 is satisfied by the C*-algebraic status table.
* O3.3 is satisfied by the Miller-Steinberg computation and the
  level-kernel dictionary.

References: Laca-Raeburn-Ramagge-Whittaker, arXiv:1301.4722.
Yoshida, arXiv:1905.03986. Miller-Steinberg, arXiv:2409.02359.
