# Information-theoretic laws

This is the reverse direction. The axes are treated as primitive
capacities. The group-theoretic statements are consequences.

The central law is the class-information sandwich. For an
extension `1 -> N -> G -> Q -> 1` with action image
`A = Im(Q -> Sym(N))`, define

    alpha(G) = log2 k(G) / log2 |G|
    iota(G)  = log2 |A|   / log2 |G|

Then

    alpha(N) - iota(G) <= alpha(G)
        <= log2|N|/log2|G| + alpha(Q) log2|Q|/log2|G|.

The lower bound is the orbit bound. The action image `A` can
identify at most `|A|` classes of `N`, so at least `k(N)/|A|`
classes survive. The upper bound is the counting bound
`k(G) <= |N| k(Q)`.

## The laws

| law | formula | status | consequence | evidence |
|---|---|---|---|---|
| normalization | `0 <= alpha(G) <= 1, equality iff G is abelian` | theorem | class label information is at most the group order | campaign alpha range 0.134 to 1.000 |
| defect | `D = log2 k(G) - H(G) = KL(uniform || class-size distribution) >= 0` | theorem | the defect is the information lost by the class distribution | identity from Shannon's inequality |
| channel bound | `iota(G) <= log2|Aut(N)| / log2|G|` | theorem | the action image is a subgroup of Aut(N) | A <= Aut(N) by definition |
| class-information sandwich | `alpha(N)-iota <= alpha(G) <= log2|N|/log2|G| + alpha(Q) log2|Q|/log2|G|` | theorem, checked | the channel can kill at most iota of the kernel; the kernel and quotient bound the extension | upper bound 156/156 rows, ratio 0.041 to 1.000 |
| source-channel criterion | `alpha(N) > iota  =>  k(G) >= 2^((alpha(N)-iota) log2|G|) > 1` | theorem | if the source exceeds the channel, the classes cannot all merge | field-orbit: k(N)=q+1, |A|=f, k(G)>=q/f |
| distortion | `class growth at length L >= 2^(alpha(G) log2|G|) = k(G)` | theorem | class count converts to class growth at the distortion length | if the distortion is polynomial and k(G_n) is exponential, the class growth is exponential |
| volume budget | `V = alpha iota q is the source-channel-distortion product` | empirical | the volume measures the available information budget | campaign max volume 0.134 |

## The check

The upper bound was checked on 156 level rows where
the kernel size and the class counts of consecutive levels are
known. It holds on
156 of 156 rows. The ratio
`k(G_n)/(|N_n| k(G_{n-1}))` ranges from 0.041 to 1.000. A ratio of 1.0 is the
sharp case: the extension creates the maximum possible number
of new classes.

The lower bound is a theorem but is not checked here. The
campaign stores the kernel size `|N|`, not the kernel class
count `k(N)`. Checking it needs a separate kernel class
computation.

## What the laws predict

* If `alpha(N) > iota`, the extension cannot merge all classes
  of the kernel. The field-orbit case is `k(N)=q+1`, `|A|=f`,
  so at least `q/f` classes survive.
* If `alpha(N) <= iota`, the channel is large enough in
  principle, but the distortion still decides the growth rate.
* The upper bound says the extension cannot be more class-rich
  than the kernel and quotient allow. The observed maximum
  ratio 1.0 shows the bound is sharp.
* The volume `alpha iota q` is the product of source, channel
  and distortion. The campaign maximum is far below the
  capacity bound, so the observed groups are budget-limited.

## Flipped consequences

The laws are constraints, not descriptions.

* To force `k(G)` small, the channel must satisfy
  `|A| >= k(N)/k(G)`. This is the design inequality for any
  class-merging extension.
* The class count is at most `|N| k(Q)`. No action can exceed
  the counting bound. The maximum is attained when the action is
  trivial and the kernel contributes all its classes.
* If the kernel is class-rich and the action image is small, the
  extension is necessarily class-rich. The field-orbit
  obstruction is the case `k(N)=q+1`, `|A|=f`.
* The defect `D` is nonnegative. A construction cannot make the
  class distribution more uniform than uniform. The defect is the
  price of non-uniformity.
* The volume is bounded by the product of the channel and
  distortion capacities. The campaign maximum 0.134 says the
  observed families use only a small fraction of the budget.

## Status

Laws 1 to 6 are theorems from the definitions and the
orbit-stabilizer theorem. The volume budget is empirical.
The exact reverse direction, a group-theoretic classification
from the three capacities alone, would require a converse to
the sandwich and a distortion theorem. The growing-rank family
is the only campaign tier in the channel-rich regime
`iota > alpha`, which is where the laws predict a twist has
room to work.

The tables are `information_laws` and
`information_law_checks`.
