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

## p=2 bitmask enumerator

`nottingham_p2.c` and `nottingham_p2b.c` are a specialized p=2
implementation. A series over F_2 is a 64-bit mask, multiplication is
XOR of shifted masks, and the conjugation move is `y ^ y^i`. They
reproduce every known p=2 class number through T=24 and are about 30
times faster than the generic code: T=24 (order `2^23`) takes 16
seconds on four threads against 489 seconds. `nottingham_p2b.c` uses a
64-bit visited bitset and has the same speed with lower memory.

```bash
gcc -O3 -march=native -fopenmp -o nottingham_p2 nottingham_p2.c
OMP_NUM_THREADS=8 ./nottingham_p2 24   # order 2^23, 755 classes
```

## p=3 fast variant

`nottingham_fast.c` precomputes the powers of the generator inverses and
uses binary exponentiation for `y^i`. It has a `--test` mode that
compares every move against the reference:

```bash
./nottingham_fast --test 9   # zero mismatches
./nottingham_fast 3 14       # 339 classes
```

The OpenMP loop variables `i` and `k` are shared in the original
`nottingham_omp.c`, which is a latent race. The fast version declares
them private. The measured p=3 speedup at T=14 is only 1.2 times,
because the tail computation dominates.

`nottingham_gen.c` and `nottingham_omp23.c` are the generator-set
reduction tests. They show that no small fixed subset of the elementary
generators reproduces the class partition, so the full move set is
needed.
