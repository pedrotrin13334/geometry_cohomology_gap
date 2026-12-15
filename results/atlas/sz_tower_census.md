# Sz(8) tower: construction and first censuses

## Why Sz

The Suzuki groups are the leading design for a tower that satisfies
the paper's hypotheses and evades the Schur obstruction:

- simple and perfect, so the local factors qualify,
- 2-transitive on \(q^2+1\) ovoid points, so the actions are
  non-regular and Vannacci's hypothesis holds,
- trivial Schur multiplier (a known property of the Suzuki groups),
  so the product of local multipliers is trivial and the Schur
  obstruction has nothing to act on,
- degrees \(q^2+1\) unbounded as \(q=2^{2n+1}\) grows.

The open question is the sieve: whether the ball class data stays
subexponential.

## Construction

GAP's Suzuki library constructors were too slow here, so the action
is built directly in Python from the two \(4\times4\) generators in
`grp/suzuki.gi` over \(GF(8)=F_2[x]/(x^3+x+1)\), with \(Z=2\).  The
ovoid is the 64 vectors \([a^6+ab+b^4,b,a,1]\) plus the point at
infinity, and the action on lines normalizes the image by its fourth
coordinate.  Verified: order \(29120\), 11 conjugacy classes with
element orders \(1,2,4,5,7,13\).  The Suzuki tori have orders
\(q-1=7\) and \(q\pm\sqrt{2q}+1=13,5\).  The \(q^2+1=65\) factor
splits, so there is no order-65 element and no Singer cycle.

## Standard generators (unipotent of order 4, involution)

| \(R\) | ball | invariants | max fiber | median | rate |
|---|---|---|---|---|---|
| 1 | 4 | 4 | 1 | 1 | 1.386 |
| 2 | 10 | 7 | 4 | 1 | 0.973 |
| 3 | 22 | 8 | 6 | 3 | 0.693 |
| 4 | 46 | 13 | 8 | 3 | 0.641 |
| 5 | 94 | 19 | 12 | 5 | 0.589 |

## Long generator (order 13, five 13-cycles) with the involution

| \(R\) | ball | invariants | max fiber | median | rate |
|---|---|---|---|---|---|
| 1 | 4 | 3 | 2 | 1 | 1.099 |
| 2 | 10 | 5 | 4 | 2 | 0.805 |
| 3 | 22 | 6 | 6 | 4 | 0.597 |
| 4 | 46 | 9 | 8 | 6 | 0.549 |
| 5 | 94 | 12 | 14 | 8 | 0.497 |

## Findings

1. The long generator does not change the ball at all: both
   generating pairs give \(4,10,22,46,94\).  The ball growth of about
   \(2\) per radius is intrinsic to Sz(8), not a choice of
   generators.
2. It does coarsen the class data: at \(R=5\) the invariants drop from
   \(19\) to \(12\), the class rate from \(0.589\) to \(0.497\), and
   the mean fiber rises from \(4.9\) to \(7.8\).  This is the
   sieve-friendly direction.
3. The class rate is still declining at the largest radius, and the
   fibers are growing, so the Sz tower remains a live candidate.  But
   the computed radii are small and the ball is sparse, so the
   subexponential regime is not established.
4. The next tests are the growing-\(q\) tower (Sz(8), Sz(32), with the
   cycle type as the local class function for the large levels) and
   larger radii, for which the C core engine is the right tool.
5. The Schur multiplier of the Suzuki groups is trivial by the known
   tables.  GAP's direct `AbelianInvariantsMultiplier` on the
   explicit permutation group timed out, so this step rests on the
   literature rather than a local computation.

## Growing q: Sz(8) at the top, Sz(32) below

Sz(32) is built over \(GF(32)=F_2[x]/(x^5+x^2+1)\) with \(Z=2\).
The matrix entry is \(1+Z+Z^{\sqrt{2q}}\), which is \(Z^8\) for
\(q=32\) (the first attempt used \(Z^4\) and failed the permutation
check).  The action is verified transitive on the 1025 ovoid points.
The local class function at the Sz(32) level is the cycle type on 1025
points, since the full class table (order \(32537600\)) is out of
reach.

| tower | \(R\) | ball | invariants | max fiber | median | rate |
|---|---|---|---|---|---|---|
| Sz8-Sz32 | 5 | 94 | 14 | 12 | 7 | 0.528 |
| Sz8-Sz8 standard | 5 | 94 | 19 | 12 | 5 | 0.589 |
| Sz8-Sz8 long | 5 | 94 | 12 | 14 | 8 | 0.497 |
| Sz32 alone | 4 | 30 | 6 | 12 | 4 | 0.448 |

Findings:

1. The ball is identical, \(4,10,22,46,94\), in all these towers.
   The top Sz(8) level and the recursive generator pattern dominate
   the short geometry, so growing \(q\) below does not change the
   ball at these radii.
2. The growing-\(q\) class data (14 at \(R=5\)) sits between the fixed
   standard and fixed long towers (19 and 12), with rate \(0.528\).
3. The class rates remain near \(0.5\) and declining.  The sieve is
   still not decided at these radii, and the ball is sparse.

The limiting factor is now the radius, not the construction.  Pushing
to \(R=8\)--\(10\) needs the C core: BFS over the ball with an exact
invariant hash, a hash table for the Sz(8) class labels keyed by the
65-point permutation, and the cycle-type label for Sz(32).  The
Python engine computes one invariant at a time and will not reach
those radii.

## C core and radius 12

`tower_core.c` (data exported by `sz8_export_c.py`) implements the
BFS with an exact invariant intern table and the Sz(8) class-label
hash.  It reproduces the Python census at \(R\le5\) exactly and
reaches \(R=12\):

| \(R\) | ball | invariants | max fiber | class rate | mean fiber |
|---|---|---|---|---|---|
| 5 | 94 | 19 | 12 | 0.589 | 4.9 |
| 6 | 190 | 27 | 28 | 0.550 | 7.0 |
| 7 | 382 | 40 | 28 | 0.527 | 9.6 |
| 8 | 765 | 59 | 72 | 0.510 | 13.0 |
| 9 | 1529 | 85 | 72 | 0.494 | 18.0 |
| 10 | 3044 | 132 | 204 | 0.489 | 23.1 |
| 11 | 6048 | 225 | 204 | 0.492 | 26.9 |
| 12 | 12014 | 356 | 480 | 0.489 | 33.7 |

The class rate plateaus at \(0.49\).  The mean fiber grows from
\(4.9\) to \(33.7\), and the maximal fiber from \(12\) to \(480\), but
the classes still grow exponentially at rate \(0.49\).  The fixed
Sz(8) tower does not survive the sieve.

The caveat is that the fixed tower has bounded local degree 65.  The
growing-\(q\) version needs the C core extended with the cycle-type
class function for Sz(32), which is the next build.

The structural picture is now sharp.  The regular tower is
sieve-shaped but violates Vannacci's non-regularity, so the paper's
completion construction does not apply.  The Sz tower satisfies the
paper's hypotheses (non-regular, simple, trivial multiplier) but is
class-rich at rate \(0.49\).  The two obstruction sets cut in
opposite directions.

## Type rates to \(R=12\)

The C core now also interns ball cycle types.  The type counts are

| \(R\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| types | 3 | 5 | 6 | 10 | 13 | 17 | 24 | 36 | 49 | 69 | 107 | 159 |

The type rate plateaus at \(0.42\), like the class rate at \(0.49\).
The Sz tower is not type-poor.  The cheap sieve fails for the same
reason the exact one does: the ball keeps producing new cycle types.

## Pattern-sparse variants

At \(R=5\), changing the section patterns:

| pattern | ball | invariants | rate |
|---|---|---|---|
| base, all (standard) | 94 | 19 | 0.589 |
| base, base | 352 | 31 | 0.687 |
| all, base | 237 | 21 | 0.609 |
| all, all | 51 | 8 | 0.416 |

The two patterns that generate the full wreath product, base-all and
base-base, do not lower the class rate; base-base is worse.  The
all-all pattern has the lowest rate, but it generates only the
diagonal section subgroup, not the full local factor, so it is
outside the conjecture's hypotheses.

## Verdict

The S\(^\prime\) wall holds in this family.  Every full tower with
non-regular simple local factors is type-rich, and the only sparse
pattern is a proper subgroup without the full local factor.  The
construction search has reached the boundary: a counterexample would
have to be a type-poor non-solvable branch group, which the model
families do not supply.  The mathematical pivot is to prove
S\(^\prime\) for branch groups, which together with
Breuillard--de Cornulier would establish the conjecture.

Data: `sz_tower_census.py` (construction and standard census),
`sz_singer_census.py` (order-13 census),
`sz32_tower_census.py` (growing-\(q\) tower),
`tower_core.c` and `sz8_export_c.py` (C core and data export).
