# C/C++ kernels

The GAP implementations are the reference implementation. The C kernels cover
the cases where the GAP enumerator is the bottleneck.

## section_profile.c

Streams through all normalized sections of a finite extension

```
1 -> N -> E -> Q -> 1
```

with an odometer over the fibers of `E -> Q`, so the Cartesian product of the
fibers is never materialized. For every section it computes the set of
cocycle values

```
c(q1,q2) = s(q1) s(q2) s(q1 q2)^-1
```

counts the distinct values, and accumulates the centralizer profile. The
wall-clock throughput on the Grigorchuk level-3 extension (order 128, kernel
order 16, 268435456 sections) is recorded in `results/benchmarks.csv`.

The GAP entry point is `SectionProfileC(E, N[, limit])`. It builds the
multiplication table of `E` on the GAP side and passes flat integer tables to
the kernel `_SectionProfileC`.

## gibbs_barcode.c

Computes the Gibbs state diagonal of

```
L = I - 1/2 sum_k theta_k (A_k + A_k^T)
```

by scaling and squaring, then runs Kruskal's algorithm on the colored
Schreier edges. The Taylor Horner steps use the sparse structure of `L` and
cost `O(g n^2)` each; only the scaling squarings are dense `n^3` products.
The kernel supports up to 1024 vertices and is used automatically by
`ColoredSchreierBarcode` when the vertex set has more than 64 points.

## nottingham_classes.c

Counts conjugacy classes of the finite Nottingham quotients

```
{ x -> x + a_2 x^2 + ... + a_t x^t }
```

of order `p^(t-1)`. Elements are encoded as base-`p` coefficient vectors.
Conjugation by the elementary generators `e_i(x) = x + x^i` uses truncated
power series, with the compositional inverse coefficients
`(-1)^n binom(n i, n)/(n(i-1)+1)`. Orbits are counted by BFS. The GAP entry
point is `NottinghamClassNumber(p, t)`.

## Build

From the package root:

```bash
make
```

This produces `bin/<GAPInfo.Architecture>/geometry_cohomology_gap.so`. The
package loads the kernel when `IsKernelExtensionAvailable` succeeds and works
without it otherwise.
