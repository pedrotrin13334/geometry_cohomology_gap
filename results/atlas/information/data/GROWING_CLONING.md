# Growing-degree cloning attempt

The aim was to extend the Rover-Nekrashevych construction to the
growing-degree tower

    G_1 = S_2,   G_n = S_(n+1) wr G_(n-1).

The level groups act on

    D_n = 2 * 3 * ... * (n+1) = (n+1)!

points. The local degree is d_n = n+1.

## The naive cloning maps

The wreath recursion gives a level-by-level map

    G_n -> G_(n+1)^(D_n) semidirect G_n,

which is the defining recursion of the tower. The top copy of G_n is
the old group. The D_n copies of S_(n+1) are the new local groups. This
is a cloning of every point of the D_n-point set into n+2 points.

The map is a homomorphism by the wreath product construction, and it is
injective on the top factor. So the first cloning axioms are satisfiable.

## The obstruction

A standard cloning system has:

* groups indexed by the number of points, usually all n,
* a fixed number of clones d,
* cloning maps that clone one point at a time, G_n -> G_(n+d-1).

The growing-degree tower has:

* groups only at the sparse degrees (n+1)!,
* a number of clones d_n = n+2 that grows with the level,
* a wreath recursion that clones every point at once, not one point.

The compatibility axioms for cloning at different positions assume a
fixed d and a contiguous index set. The tower violates both. The
all-points wreath recursion is a product of cloning maps at every
point, not a single cloning map.

So the standard cloning-system theorem does not apply. The level groups
and the recursion are well defined, but the finite-presentation
machinery is not.

## What would be needed

A growing cloning system theorem: a sequence of groups G_n at sparse
degrees D_n, with cloning maps whose number of clones d_n is part of
the data, and a finite-presentation criterion for the associated
Thompson-like group. The Houghton groups and the finite-germ-extension
results for non-uniformly bounded automata are the closest existing
frameworks, but neither covers this exact tower.

The direct V-trick extension is therefore not available. The
growing-degree tower remains a finite-level construction until such a
theorem is proved.
