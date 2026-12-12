# Obstruction to the L(n) threshold estimate

The conditional orbit-counting theorem assumed

    L(n) <= e^(c sqrt n),

where `L(n)` is the maximum word length of a conjugacy-class
representative in `G_n = A_(n+4) wr G_(n-1)`.

## The counterexample

A conjugacy class of `G_n` can have a nontrivial local element on
every one of the `D_(n-1)` blocks. Conjugation permutes the
blocks and conjugates the local values, but it does not remove
the support. Any representative must have a nontrivial local
element on every block.

The word length is at least the number of blocks, because each
block's local element needs its own generator. Therefore

    L(n) >= D_(n-1) = (n+3)!/4!,

which is superexponential in `n`.

So the threshold conjecture is false. The conditional theorem
is vacuous.

## The support-size reformulation

The orbit-counting lemma does not need the maximum over all
classes. It needs the support size `s` of classes reachable by
words of length at most `R`.

The number of classes with support `s` is at most

    k(A_(n+4))^s

times the number of support choices. The word length is at least
`s`, so the sum over `s <= R` is not controlled by the local
class bound alone. Further merging by the shift and the top
action is needed.

## Status

The threshold route is closed. The orbit-counting lemma remains
open, now in support-size form.

The table is `threshold_obstruction`.
