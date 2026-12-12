# Fixed-target Osin ansatz

The first multi-shift design collapsed at stage 2. The next
variant uses a fixed target `x` and a single internal stable
letter `t`.

    r1 = t^-1 a t x^-1,
    r2 = t w(x,a),
    psi fixes x.

Stage `k` is the quotient by the `psi^j` images of `r1` and
`r2`. All conjugacy relations point to the same target `x`, as
in Osin's construction. This avoids the `a`-to-`b`-to-`c` chain
collapse.

## Observed behaviour

GAP tested five images of `a` and five images of `t`, with two
short words `w`.

* Most stage-2 groups are trivial.
* A few are finite of order 2.
* One case stays infinite:
  `psi(x)=x`, `psi(a)=a x a^-1`, `psi(t)=t`, `w=[x,a]`.
  Its abelianization is `Z` and it has five low-index
  subgroups.
* No tested combination gives trivial abelianization and an
  infinite group.

## Longer-word search

A second search used ten images of `a`, twelve images of `t`,
and six random words of lengths 8, 10 and 12, for 720 stage-2
groups split across eight shards.

The necessary filter left 468 candidates. Of these, 369 have
`Size=1`. The other 99 did not finish a `Size` computation
within 30 seconds.

Representative 128 has `a->a*x`, `t->t*a*t^-1` and
`w=a*x^2*a^4*x*a^2`. KBMAG failed to build an automatic
structure, `IsTrivial` did not finish in 60 seconds, there is
no `A5` quotient, and Knuth-Bendix with 5000 equations failed.
The group is not yet known to be trivial or infinite.

## Decision procedure

Substituting `t=w^-1` gives a two-generator presentation for
each unresolved candidate. All 99 reduced groups have trivial
abelianization, no proper subgroup of index at most 6, and a
`Size` computation that times out.

Representative 128 has no quotient to `A5`, `A6`, `A7`,
`PSL(2,7)`, `PSL(2,8)`, `PSL(2,11)`, `PSL(2,13)`, `PSL(2,16)`,
`PSL(2,17)`, `PSL(2,19)` or `PSL(3,3)`. The `A8` search timed
out. KBMAG's automatic structure fails with the maximum number
of word-differences exceeded, with and without the `diff1`
option. The 600-second `Size` and `IsTrivial` run on the
reduced representative times out. The coset table calculation
repeatedly increases its limit and returns no verdict.

The group is not yet known to be trivial or infinite. The
evidence is consistent with an infinite simple group, but it is
not a proof.

## Lesson

The fixed target is the right shape, but short seed words and a
fixed stable letter still over-constrain the group. The next
design needs longer small cancellation words and a nontrivial
action on the stable letters.

The table is `hnn_fixed_target`.
