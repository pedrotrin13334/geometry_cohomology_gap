# Standalone Nottingham enumerator

This is the development version of the enumerator in `src/nottingham_classes.c`.
It uses `-O3 -march=native` and is faster than the GAP kernel built by `gac`.
It reproduces the same class numbers.

```bash
make
./nottingham_classes 3 15   # order 3^14, 441 classes, about 4 minutes
./validate                  # arithmetic checks at t=13
```

The first argument is the prime, the second is the order exponent plus one
(the quotient has order `p^(t-1)`).

`nottingham_omp.c` is the OpenMP version. It precomputes the generator
inverses, uses mod-3 conditional arithmetic, and parallelises the BFS
frontier. With eight threads it runs `t=14` in about 26 seconds against
62 seconds for the serial version.

```bash
make
OMP_NUM_THREADS=8 ./nottingham_omp 3 16   # order 3^15
```
