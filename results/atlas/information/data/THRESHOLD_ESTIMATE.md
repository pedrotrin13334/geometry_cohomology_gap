# Threshold estimate and conditional orbit counting

The orbit-counting lemma reduces to the threshold `L(n)`, the
maximum word length of a conjugacy-class representative in `G_n`.

## The conjecture

    L(n) <= e^(c sqrt n).

The local groups `A_(n+4)` have class number `e^(O(sqrt n))`,
so a representative supported on one block per distinct local
class label has support `e^(O(sqrt n))`. The remaining cost is
moving between the support blocks. The conjecture is that this
cost is also subexponential in `n`.

## Conditional theorem

Assume `L(n) <= e^(c sqrt n)` and that the number of
`psi`-orbits on the product of local class sets up to level `n`
is at most `e^(c sqrt n)`. Then the number of conjugacy classes
of `Gamma_A` reachable by words of length at most `R` is
subexponential in `R`.

Proof sketch. If `L(n) <= e^(c sqrt n) <= R`, then

    n = O(log^2 R).

At level `n`, the finite quotient class count is

    k(G_n) = e^(alpha_n log |G_n|).

With `n = O(log^2 R)`, the dominant term is

    log k(G_n) = O((log^2 R)! sqrt n)
               = e^(O(log^2 R log log R))
               = e^(o(R)).

Summing over the `O(log^2 R)` levels, and multiplying by the
`e^(O(sqrt n))` shift orbit count, still gives `e^(o(R))`.

## What is missing

The estimate `L(n) <= e^(c sqrt n)` is not proved. It is a
word-metric statement about the alternating tower. The shift
orbit bound is also not proved.

The conditional theorem shows that these two estimates are
enough. The remaining work is purely word-metric and
orbit-theoretic.

The table is `threshold_estimate`.
