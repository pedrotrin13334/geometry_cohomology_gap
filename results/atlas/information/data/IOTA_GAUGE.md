# Iota gauge test on the level-2 channel groups

The atlas iota is not an abstract invariant of the extension.
It is computed from a generating set of the quotient and a
choice of lifts. This script varies both.

## Method

For a level group $P$ with kernel $N$ of the level map and
quotient $Q=P/N$:

* choose a generating set of $Q$,
* lift each generator to $P$,
* act on $N$ by conjugation,
* compute the action image and its intersection with the
  inner automorphisms of $N$,
* record the normalized action image
  $I_\alpha/\log_2|P|$ and the normalized outer action
  $I_\alpha^{\mathrm{out}}/\log_2|P|$.

The atlas iota for the sweep and channel rows is the
normalized action image. The base generating set is GAP's
`GeneratorsOfGroup(Q)` with `PreImagesRepresentative` lifts.
The variants replace the generators by other generating sets
and shift the lifts by elements of $N$.

## Results

| group | action iota min | action iota max | outer iota min | outer iota max | base action | atlas |
|---|---|---|---|---|---|---|
| auto_002498 | 0.443426 | 0.903287 | 0.250000 | 0.250000 | 0.903287 | 0.903287 |
| auto_011953 | 0.785864 | 1.000000 | 0.276767 | 0.276767 | 1.000000 | 1.000000 |

## What this means

The action-image iota, which is the atlas iota, changes
with the generating set. The base set reproduces the
atlas value. Other generating sets give smaller action
images. The atlas iota is therefore a presentation
statistic, not an invariant of the extension.

The outer iota is invariant in the sample: 0.2500 for
auto_002498 and 0.2768 for auto_011953. The outer action
image is S3 in every variant. The variation of the
action image is entirely by inner automorphisms.

The channel class therefore has a generator-dependent
iota near 1. The invariant outer iota is much smaller.
The q-margin recomputed with the outer iota is still
positive at level 2: 0.2045 for auto_002498 and 0.2666
for auto_011953, against 0.8578 and 0.9898 with the
atlas iota. The positive margin survives, but the claim
that it is automatic at iota=1 is a gauge artifact.

The maximal-merging feasibility changes in the same way.
With the atlas iota, alpha+2iota is 2.238 for auto_002498
and 2.437 for auto_011953, outside the feasible region.
With the outer iota, it is 0.931 and 0.991, inside the
region. The channel class is not a non-maximal exception.
It is a maximal-merging point once the invariant iota is
used.

The structural replacement is the cost or the L2-Betti
defect of the boundary action, which are orbit equivalence
and measure equivalence invariants. The sandwich lower
bound and the source-channel criterion must use the
invariant defect, not the generator-dependent action image.

The class defect of C117 does not use iota, so the exact
part of the composition-defect result is unaffected. The
three-axis manifold, however, has one axis that is not an
invariant at finite level. That is the gap the cost bridge
has to close.

Tables: `iota_gauge` and `iota_gauge_summary`.
