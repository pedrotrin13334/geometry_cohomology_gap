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

## Planned: gibbs_barcode.c

Dense scaling-and-squaring computation of the Gibbs state diagonal and
Kruskal's algorithm on the colored Schreier edges, to move
`ColoredSchreierBarcode` beyond the current 64-vertex limit.

## Build

From the package root:

```bash
make
```

This produces `bin/<GAPInfo.Architecture>/geometry_cohomology_gap.so`. The
package loads the kernel when `IsKernelExtensionAvailable` succeeds and works
without it otherwise.
