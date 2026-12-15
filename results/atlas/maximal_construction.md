# The maximal construction against every check

The construction: the growing Suzuki tower.  The levels are the
Suzuki groups \(\mathrm{Sz}(q)\) in their 2-transitive ovoid actions,
with \(q=2^{2n+1}\) and degrees \(q^2+1=65,1025,16385,\dots\).  The
compatible family uses two generators per level, a torus element of
the largest available order and an involution, with the base and all
section patterns.  The group is the inverse limit's dense subgroup.

The checks accumulated in the program, and the status of the
construction:

| check | requirement | construction | status |
|---|---|---|---|
| local factor | non-abelian finite simple | \(\mathrm{Sz}(q)\) | pass |
| unbounded degree | degrees unbounded | \(65,1025,16385,\dots\) | pass |
| Vannacci, perfect | transitive perfect factors | simple 2-transitive | pass |
| Vannacci, non-regular | distinct point stabilizers | 2-transitive action | pass |
| Vannacci, bounded generators | uniformly bounded | two | pass |
| Schur obstruction | trivial local multipliers | Suzuki multipliers trivial | pass |
| direct limit | strict, not finitely generated | growing tower, so the group is the inverse limit's dense subgroup | pass by design |
| dense subgroup | finitely generated | Vannacci dense subgroup | pass |
| word growth | exponential | ball \(4,10,22,46,94\) at radius one to five | pass |
| level exponents | unbounded | the unbounded-exponent theorem | pass |
| type-poor | ball types subexponential | type rate \(0.3\) to \(0.5\) | fail |
| class-poor | class rate near zero | class rate \(0.49\) to \(0.53\) | fail |
| contraction | fiber bound | open | open |

## The incompatibility

The construction passes every check that concerns its structure and
its hypotheses: simple factors, unbounded degree, non-regular
actions, bounded generators, trivial Schur multipliers, a finitely
generated dense subgroup, exponential word growth, and unbounded
level exponents.

It fails exactly the two checks that would make it a counterexample,
the type-poor and class-poor conditions.  Those failures are not
accidents of this construction.  The non-solvable simple-factor
towers are type-rich and class-rich in every computed case, and the
S-prime wall says that the type-poor non-solvable towers do not
exist in the model families.  The construction passes the structural
checks and fails the counterexample checks because the class
richness the conjecture predicts is exactly what the balls show.

The contraction check is open.  It is the one remaining quantitative
requirement, and the regular-addressing design is the only path to it
inside the conjecture's hypothesis.

## What this means

There is no construction in the current design space that passes
both the structural checks and the counterexample checks.  The
maximal construction satisfies everything except the two conditions
that would contradict the conjecture.  This is the construction form
of the S-prime wall and of the empirical type and class richness of
every simple-factor tower we can compute.

Data: `sz_tower_census.py`, `sz32_tower_census.py`,
`sz_singer_census.py`, `tower_core.c`, and the family comparison in
`s_prime_proof_attempt.md`.
