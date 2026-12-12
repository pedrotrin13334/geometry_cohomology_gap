# First computational test of the stationary Osin ansatz

The ansatz is a three-generator L-presentation.

    F = < a, b, t >,
    r1 = t^-1 a t b^-1,
    r2 = t w(a,b),
    shift psi with psi(t) = t.

Stage `k` is the quotient by the `psi^j` images of `r1` and `r2`
for `j = 0,...,k-1`. The semidirect product with `psi` is
finitely presented.

## Observed behaviour

* Stage 1 is infinite with abelianization `Z` and several
  low-index subgroups, for every tested seed word `w`.
* For `psi = [a*b, a, t]` and every tested `w`, stage 2 is the
  trivial group.
* Several other `psi` and `w` combinations give a stage-2 group
  of order 2.
* `psi = [a*b, b*a, t]` with `w = [a,b]` keeps abelianization
  `Z` at stages 1 to 7. The group is infinite but not perfect.
* No tested combination gives a perfect infinite stage.

## Sharded search

The full search covers 396 stage-2 groups: four base
endomorphisms, eleven images of `t`, word lengths 4, 6 and 8,
and three random trials each. It was split across eight cores.

The necessary filter, trivial abelianization and no proper
subgroup of index at most 5, left 167 candidates. Every one of
them has `Size=1`. No infinite perfect stage was found in the
tested space.

## Lesson

A single shift with a seed conjugacy relation either collapses
the group, makes it finite, or leaves an abelian quotient. The
naive stationary ansatz does not reproduce Osin's collapse.

The stationary Osin limit needs a more sophisticated small
cancellation design: longer seed words, more seed generators, a
non-trivial action on the stable letter, or a non-stationary
approximation with several shifts.

The table is `hnn_ansatz`.
