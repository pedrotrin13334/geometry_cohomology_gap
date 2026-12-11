# Fixed alternating tower

The growing-degree tower is not finitely presented by the standard
cloning-system theorem. The way around the obstruction is to fix
the local degree and let the local group be large.

For a fixed finite group `H <= S_d`, the iterated wreath tower

    G_1 = H,   G_n = H wr G_(n-1)

is the level tower of the Rover-Nekrashevych group `V_d(H)`. That
group is finitely presented for every finite `H`. Take `H = A_d`.

## The upper bound

Every element of `H wr K` has a top part in `K` and a base part in
`H^d`, where `d` is the degree of the action of `K`. The base has
at most `k(H)^d` conjugacy classes, and conjugating by `K` can only
merge them. Therefore

    k(H wr K) <= k(K) k(H)^d.

With `G_n = H wr G_(n-1)` the top group acts on `d^(n-1)` leaves,
so

    log k(G_n) <= log k(G_(n-1)) + d^(n-1) log k(H).

Unrolling gives the geometric sum

    log k(G_n) <= ((d^n - 1)/(d - 1)) log k(H).

The order is

    log |G_n| = ((d^n - 1)/(d - 1)) log |H|.

Dividing, the factors cancel and

    alpha_n <= log k(H) / log |H|

for every `n`.

For `H = A_d` the right side is `log k(A_d) / log (d!/2)`, which
tends to zero with `d`.

## The table

The lower bound is the identity-class bound

    k(G_n) >= d^(d^(n-1)) / |G_(n-1)|,

which gives the limit

    alpha_n >= ((d-1) log d - log |A_d|) / (d log |A_d|).

| d | order | k(A_d) | upper alpha | lower alpha | level-2 k | level-2 alpha |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 3 | 1.000000 | 0.333333 | n/a | n/a |
| 4 | 12 | 4 | 0.557886 | 0.168414 | 78 | 0.350654 |
| 5 | 60 | 5 | 0.393088 | 0.114470 | 337 | 0.236916 |
| 6 | 360 | 7 | 0.330594 | 0.087004 | n/a | n/a |
| 7 | 2520 | 9 | 0.280544 | 0.070105 | n/a | n/a |
| 8 | 20160 | 14 | 0.266263 | 0.058577 | n/a | n/a |
| 9 | 181440 | 18 | 0.238702 | 0.050185 | n/a | n/a |
| 10 | 1814400 | 24 | 0.220526 | 0.043799 | n/a | n/a |
| 11 | 19958400 | 31 | 0.204293 | 0.038776 | n/a | n/a |
| 12 | 239500800 | 43 | 0.194941 | 0.034725 | n/a | n/a |
| 13 | 3113510400 | 55 | 0.183326 | 0.031391 | n/a | n/a |
| 14 | 43589145600 | 72 | 0.174572 | 0.028602 | n/a | n/a |
| 15 | 653837184000 | 94 | 0.166995 | 0.026236 | n/a | n/a |
| 16 | 10461394944000 | 123 | 0.160520 | 0.024205 | n/a | n/a |
| 17 | 177843714048000 | 156 | 0.153903 | 0.022444 | n/a | n/a |
| 18 | 3201186852864000 | 200 | 0.148403 | 0.020904 | n/a | n/a |
| 19 | 60822550204416000 | 254 | 0.143281 | 0.019547 | n/a | n/a |
| 20 | 1216451004088320000 | 324 | 0.138818 | 0.018342 | n/a | n/a |
| 21 | 25545471085854720000 | 408 | 0.134519 | 0.017267 | n/a | n/a |
| 22 | 562000363888803840000 | 513 | 0.130610 | 0.016301 | n/a | n/a |
| 23 | 12926008369442488320000 | 641 | 0.126941 | 0.015429 | n/a | n/a |
| 24 | 310224200866619719680000 | 804 | 0.123672 | 0.014638 | n/a | n/a |
| 25 | 7755605021665492992000000 | 997 | 0.120480 | 0.013919 | n/a | n/a |
| 26 | 201645730563302817792000000 | 1236 | 0.117547 | 0.013261 | n/a | n/a |
| 27 | 5444434725209176080384000000 | 1526 | 0.114781 | 0.012658 | n/a | n/a |
| 28 | 152444172305856930250752000000 | 1883 | 0.112217 | 0.012104 | n/a | n/a |
| 29 | 4420880996869850977271808000000 | 2308 | 0.109746 | 0.011592 | n/a | n/a |
| 30 | 132626429906095529318154240000000 | 2829 | 0.107452 | 0.011118 | n/a | n/a |
| 31 | 4111419327088961408862781440000000 | 3451 | 0.105252 | 0.010678 | n/a | n/a |
| 32 | 131565418466846765083609006080000000 | 4209 | 0.103197 | 0.010269 | n/a | n/a |
| 33 | 4341658809405943247759097200640000000 | 5109 | 0.101217 | 0.009888 | n/a | n/a |
| 34 | 147616399519802070423809304821760000000 | 6194 | 0.099347 | 0.009532 | n/a | n/a |
| 35 | 5166573983193072464833325668761600000000 | 7485 | 0.097554 | 0.009198 | n/a | n/a |
| 36 | 185996663394950608733999724075417600000000 | 9038 | 0.095859 | 0.008885 | n/a | n/a |
| 37 | 6881876545613172523157989790790451200000000 | 10871 | 0.094222 | 0.008592 | n/a | n/a |
| 38 | 261511308733300555880003612050037145600000000 | 13063 | 0.092667 | 0.008315 | n/a | n/a |
| 39 | 10198941040598721679320140869951448678400000000 | 15654 | 0.091171 | 0.008054 | n/a | n/a |
| 40 | 407957641623948867172805634798057947136000000000 | 18738 | 0.089743 | 0.007808 | n/a | n/a |

The exact level-2 rows are `A_4 wr A_4` with 78 classes and
`A_5 wr A_5` with 337 classes. The latter gives alpha 0.2369,
below the A4 tower level-4 value of 0.2713. The `A_6 wr A_6`
computation was stopped after 60 seconds, so its level-2 row is
left open.

## What this proves

For every `epsilon > 0` there is a finitely presented group, namely
`V_d(A_d)` for `d` large, whose level class exponents are all below
`epsilon`. The infimum of the asymptotic class exponent over
finitely presented self-similar groups is zero.

This bypasses the growing-degree obstruction. It does not give one
finitely presented group with `alpha_n -> 0`. For fixed `d` the
upper bound is a positive constant, and the lower bound is also
positive. A single group with `alpha_n -> 0` still needs the
growing-degree tower, and that remains outside the standard
cloning-system theorem.

The table is `fixed_alternating_bounds`.
