# Rover-Nekrashevych candidate

The candidate was `V_4(A_4)`, the A4-synchronous
Rover-Nekrashevych group. It is finitely presented, virtually
simple, contains the Higman-Thompson group `V_4`, and has
exponential word growth.

Its level-`n` quotient is the A4 iterated wreath tower:

| level | group | order | classes | alpha | identity bound | bound alpha |
|---:|---|---:|---:|---:|---:|---:|
| 1 | A4 | 12 | 4 | 0.557886 | n/a | n/a |
| 2 | A4 wr A4 | 248832 | 78 | 0.350654 | 21.3333 | 0.246309 |
| 3 | A4 wr (A4 wr A4) | 46005119909369701466112 | 3105414 | 0.286466 | 17260.5 | 0.186961 |
| 4 | A4 wr G3 | 53753396865894868952730603441893626541442689995550581177948499244381184879957767002869727232 | 7749912163343953325022378 | 0.271331 | 7.39662e+15 | 0.172996 |

## The positive lower bound

The identity class of `G_{n-1}` contributes to `k(G_n)` the number
of orbits of `G_{n-1}` on the 4-colourings of its `4^(n-1)`
leaves. That number is at least the number of colourings divided
by the group order, so

    k(G_n) >= 4^(4^(n-1)) / |G_{n-1}|.

Since `|G_{n-1}| = 12^((4^(n-1)-1)/3)`, this gives

    log k(G_n) >= 4^(n-1) log 4 - ((4^(n-1)-1)/3) log 12.

Dividing by `log |G_n| = ((4^n-1)/3) log 12` and taking the
limit,

    alpha_n >= log(16/3) / (4 log 12) + o(1) = 0.1684 + o(1).

So `alpha_n` does not tend to zero. The direction `alpha_n -> 0`
is refuted.

## The candidate fails

By the lift argument, every class of the level-`n` quotient has a
representative in `V_4(A_4)` of word length `O(4^n)`. Therefore

    k_V(C 4^n) >= k(G_n) >= exp(0.558 4^(n-1)).

This is exponential in the radius. `V_4(A_4)` has exponential
conjugacy growth. It satisfies Guba-Sapir and is not a
counterexample.

The finite exponents 0.5579, 0.3507, 0.2865 and 0.2713 lie above
the bound, as they must. The bound is 0.2463 at level 2, 0.1870
at level 3 and 0.1730 at level 4, approaching 0.1684.

The table is `rover_nekrashevych`.
