# Computational logbook

Chronological record of the computations and the interpretation of each result.
All times are measured on the same machine with GAP 4.16.0 and FR 2.4.13.

## 2026-12-08

### Package and kernels

- Pure GAP core completed: `CentralizerSpectrum`, `CloudDistanceMatrix`,
  `ExtensionProfile`, `TwistPair`, `OrbitalComplex`, `ColoredBettiNumbers`,
  `ColoredSchreierBarcode`, `ResidualLoss`, and the FR level functions.
- Kernel `src/section_profile.c` (`SectionProfileC`) streams normalized
  sections. Validated against `ExtensionProfile` on D8/C4, Q8/C4, D8xC4/D8,
  and Grigorchuk level 2. A full level-3 profile over `268435456` sections
  takes `77.72` s CPU and `79.12` s wall.
- Kernel `src/gibbs_barcode.c` (`GibbsBarcodeC`) computes the Gibbs state by
  scaling and squaring with sparse Horner steps. Validated against
  `ColoredSchreierBarcode` on C4, disconnected graphs, random 6-point
  actions, and Grigorchuk levels 2-4. Level-10 barcode (`1024` vertices)
  takes `136` ms CPU.
- `ConjugacyLiftProfile(E,N)` implements the class-count recursion
  `k(E) = sum over classes of Q of the number of orbits of
  pi^{-1}(C_Q(q)) on the fiber`. It does not call `ConjugacyClasses(E)`.
  Validated on D8/C4, Q8/C4, and Grigorchuk levels 2-5. Level 5 reproduces
  `k(G_5)=619` from `61` quotient classes with fibers of size `1024` in
  `1138` ms CPU.

### Centralizer spectra

Grigorchuk group, levels 1-6. Columns: `|G_n|`, class number `k`, number of
distinct centralizer sizes.

| n | order | k | sizes |
|---|-------|---|-------|
| 1 | 2 | 2 | 1 |
| 2 | 8 | 5 | 2 |
| 3 | 128 | 20 | 5 |
| 4 | 4096 | 61 | 9 |
| 5 | 4194304 | 619 | 17 |
| 6 | 2^42 | 61216 | 37 |

Other groups:

| group | n | order | k | sizes | CPU |
|-------|---|-------|---|-------|-----|
| Basilica | 4 | 4096 | 64 | 9 | 49 ms |
| Basilica | 5 | 8388608 | 776 | 19 | 837 ms |
| Gupta-Sidki | 4 | 1162261467 | 18091 | 14 | 7.9 s |
| Fabrykowski-Gupta | 4 | 3^29 | 585265 | 25 | 364 s |
| Hanoi H^(3) | 3 | 816293376 | 427 | 77 | 150 ms |

The class equation `sum m(c) = |G|` was checked for Grigorchuk levels 1-6.
The spectra agree with the character-table centralizer sizes for Grigorchuk
levels 3 and 4.

### Orbital ranks

Grigorchuk and Basilica: rank `n+1` for the level actions.
Gupta-Sidki and Fabrykowski-Gupta: rank `2n+1`.
Hanoi H^(3): rank `n+1`.

### Twist pairs

Grigorchuk level extensions. `I_alpha` is the action defect.

| n | kernel order | quotient order | I_alpha | I_alpha_out | split |
|---|--------------|----------------|---------|-------------|-------|
| 2 | 4 | 2 | 1 | 1 | yes |
| 3 | 16 | 8 | 3 | 3 | yes |
| 4 | 32 | 128 | 7 | 7 | no |
| 5 | 1024 | 4096 | 12 | 12 | no |

Hanoi level 2: `|H_2|=648`, kernel order `108`, `I_alpha=4.1699`,
`I_alpha_out=2.58496`, split.

### Exact non-abelian section profiles

| E | kernel | quotient | sections | minDistinct | minimizers | profile |
|---|--------|----------|----------|-------------|------------|---------|
| SmallGroup(64,31) | Q8 | C8 | 2097152 | 2 | 528 | [[64,64]] |
| SmallGroup(64,97) | D8 | C4xC2 | 2097152 | 2 | 1040 | [[64,64]] |

In both cases all cocycle values are central and `I_c=1`.

### Conjugacy density

Define `delta_n = log k(G_n) / log |G_n|` and
`eta_n = log(k(G_n)/k(G_{n-1})) / log |K_{n-1,n}|`.

Grigorchuk:

| n | k | delta | eta | k / |G|^{1/3} |
|---|---|-------|-----|----------------|
| 3 | 20 | 0.617 | 0.500 | 3.97 |
| 4 | 61 | 0.494 | 0.322 | 3.81 |
| 5 | 619 | 0.422 | 0.334 | 3.84 |
| 6 | 61216 | 0.379 | 0.331 | 3.74 |

Basilica level 5: `k=776`, `eta=0.327`, `k/|G|^{1/3}=3.82`.

The ratio `k(G_n)/|G_n|^{1/3}` is nearly constant near `3.8` for both binary
branch groups. This is the empirical basis of the cube-root conjecture:
`k(G_n) = Theta(|G_n|^{1/3})`.

Class-lift profiles for Grigorchuk:

| n | quotient classes | k | min | max | mean | identity fiber |
|---|------------------|---|-----|-----|------|----------------|
| 2 | 2 | 5 | 2 | 3 | 2.5 | 3 |
| 3 | 5 | 20 | 2 | 6 | 4.0 | 6 |
| 4 | 20 | 61 | 1 | 7 | 3.05 | 7 |
| 5 | 61 | 619 | 1 | 42 | 10.15 | 28 |

The mean lift count at level 5 is `10.15` against `|K|^{1/3}=10.08`.
At level 4 it is `3.05` against `32^{1/3}=3.17`.

### Bounds

The recursion gives `k(Q) <= k(E) <= k(Q)|N|`. The sharper bound
`k(E) <= k(Q)k(N)` was tested on 21,935 normal subgroup pairs in groups of
order at most 64, with no violation. It still needs a proof.

### GAP limitations and C candidates

- `ConjugacyClasses` of large pc groups is the true bottleneck. Grigorchuk
  level 6 takes 111 s for 61,216 classes. Level 7 is predicted to have about
  `6e8` classes and is out of reach.
- `ConjugacyLiftProfile` is limited by fiber orbit enumeration in GAP.
  For elementary abelian kernels the action on a fiber is affine over `F_p`.
  A C kernel that receives the affine generators and runs BFS on `p^d` points
  would compute lift profiles at level 6 and beyond without class
  enumeration.
- `SectionProfileC` needs the multiplication table of `E`, which caps the
  group order at 4096 and the kernel at moderate size.
- `GibbsBarcodeC` has an artificial 1024-vertex cap. The dense squaring cost
  and memory allow about 16k vertices within an hour.
- `TwistPair` enumerates `Elements(N)` and builds permutation actions on `N`.
  It is limited to kernels of order about `10^5`.

### Literature survey (distilled)

The survey found these open problems closest to the package:

1. Hereditary conjugacy separability of Gupta-Sidki groups
   (Bishop-Ferov-Pengitore, arXiv:2409.06200). Needs subgroup quotient
   machinery not in the package.
2. Commutator width 2 of the Grigorchuk group (Fink, IJAC 24 (2014),
   Question 4). A level quotient of width greater than 2 would disprove it.
3. Twisted conjugacy separability of the Grigorchuk group
   (D'Angeli-Rodaro, arXiv:2611.14127, Question 9.3). Needs twisted orbit
   counting.
4. Conjugacy class growth in pro-p groups (Jaikin-Zapirain, JLMS 68 (2003)).
   The cube-root conjecture is a quantitative refinement for binary branch
   groups.
5. Lamplighter R-infinity residual cases (Troitsky, arXiv:2208.13018).
6. Hanoi double coset separability (D'Angeli-Rodaro, Questions 9.1-9.2).

References from the survey are marked for DOI verification before they enter
the bibliography.

## Files

- `results/grigorchuk/`: spectra, orbitals, twist pairs, section profile,
  barcodes, lift profiles.
- `results/other_groups/`: spectra summary, orbitals.
- `results/nonabelian_extensions/`: exact profiles for order-64 extensions.
- `results/benchmarks.csv`: wall time, CPU time, peak RSS.
- `results/raw/archive_2026-12-08.tar.gz`: scripts and raw outputs.

## 2026-12-08: reverse-engineering search for subexponential class growth

Goal: use the class-lift recursion to search for a self-similar group whose
level quotients have subexponential conjugacy class growth.

### Identity orbit counts

The identity fiber alone forces `k(G_n) >= omega_n`. The exponent
`alpha = log(omega)/log|K|` is the first screening quantity.

Grigorchuk: `omega = 3, 6, 7, 28, 482` at kernel dimensions
`d = 2, 4, 5, 10, 20`, giving `alpha = 0.79, 0.65, 0.56, 0.48, 0.45`.
The exponent decreases but stays positive at level 6.

Sylow tower (maximal coordinate action): `omega = 3, 6, 21, 231` at
`d = 2, 4, 8, 16`, giving `alpha = 0.79, 0.65, 0.55, 0.49`. The maximal
permutation action is worse than Grigorchuk at the same dimensions.

Gupta-Sidki level 4: `omega = 2281` at `d = 12`, so `alpha = 0.59`.

Conclusion: the permutation-module design does not give polynomial identity
orbits. Even the full Sylow action has an exponentially growing orbit count.

### Sylow tower class numbers

| depth | order | classes | eta |
|-------|-------|---------|-----|
| 3 | 128 | 20 | 0.500 |
| 4 | 32768 | 230 | 0.441 |
| 5 | 2^31 | 26795 | 0.429 |

The extremal transitive tower has a positive exponent near 0.43.

### GGS groups

For `p=3`, the two groups are the Fabrykowski-Gupta type
(`e=[0,1]`, orders `3, 81, 59049, 3^29`, classes `3, 17, 169`) and the
Gupta-Sidki type (`e=[1,1]`, orders `3, 81, 19683, 3^23`, classes
`3, 17, 99`). The exponent `eta_3` is `0.348` and `0.321`.

For `p=5`, all eight vectors have level-2 order `5^6`, `649` classes, and
`eta_2 = 0.605`. Increasing the prime makes the exponent worse.

For `p=7`, level-2 order is `7^8 = 5764801`; the class count is not yet
computed.

### Custom section search

Two-generator p-ary automata with a fixed odometer and the second generator
sections ranging over `{identity, a, b}`. For `p=3` (27 machines) and `p=5`
(243 machines), the best `eta_3` is `0.321`, attained by the Gupta-Sidki
type group. No custom machine improves on the known families.

### Automaton screens

- All 3-state binary automata with transitions over the full state set
  (5832 machines): largest level-3 order 128, best `eta_3 = 0.485`.
- The 4-state and 5-state screens in `/tmp` used transitions in `{1,2}`
  only and are invalid for the intended search. They are archived as
  rejected runs.

### Hanoi branching family

Hanoi H^(k) level-2 class numbers, computed through permutation groups:

| k | level-2 order | classes | eta_2 |
|---|---------------|---------|-------|
| 3 | 648 | 14 | 0.329 |
| 4 | 3981312 | 116 | 0.262 |
| 5 | 1492992000000 | 793 | 0.204 |

For H^(3), level 3 has 427 classes and `eta_3 = 0.243`. Level 4 requires
about 953 GB with the current class algorithm, so the trend cannot be
followed. The Hanoi groups are not p-groups.

### Nottingham quotients

Matrix construction of the Nottingham quotients over F_3, with `m` the
truncation parameter and order `3^(m-1)`.

| m | order | classes | delta |
|---|-------|---------|-------|
| 3 | 9 | 9 | 1.000 |
| 4 | 27 | 11 | 0.728 |
| 5 | 81 | 17 | 0.645 |
| 6 | 243 | 35 | 0.647 |
| 7 | 729 | 41 | 0.563 |
| 8 | 2187 | 59 | 0.530 |
| 9 | 6561 | 113 | 0.538 |
| 10 | 19683 | 131 | 0.493 |
| 11 | 59049 | 185 | 0.473 |

The density decreases. The sequence is being extended to `m = 15` and
beyond. This is the current best candidate for a uniserial-kernel
construction, since the level kernels are expected to be uniserial over a
cyclic quotient.

### Design conclusions

- Permutation-module kernels fail: a transitive p-group action on F_p^m
  does not give polynomial orbit counts. The Sylow tower has exponent
  about 0.49.
- The viable target is a uniserial (unitriangular) kernel module, where
  the orbit count is at most d+1.
- The Nottingham quotients are the natural test family for this structure.

### Nottingham lift profile

The kernel of `N_3(m) -> N_3(m-1)` has order 3, so every class of the
quotient lifts to either one or three classes. The distribution of lift
counts is:

| m | classes | quotient classes | splits (lift 3) |
|---|---------|------------------|-----------------|
| 5 | 17 | 11 | 3 |
| 6 | 35 | 17 | 9 |
| 7 | 41 | 35 | 3 |
| 8 | 59 | 41 | 9 |
| 9 | 113 | 59 | 27 |
| 10 | 131 | 113 | 9 |
| 11 | 185 | 131 | 27 |

The class number obeys `k_m = k_{m-1} + 2 s_m`, where `s_m` is the number
of splitting classes. The sequence `s_m` is `1, 3, 9, 3, 9, 27, 9, 27`
for `m = 4..11` (starting with `m=4`). The growth is therefore driven by
the splitting classes, not by the identity fiber.

### Palfy abundance formula

P. Hall's class number formula for a p-group of order `p^(2n+e)` is

    k(G) = (p^2-1) n + p^e + (p^2-1)(p-1) a,

where `a` is the abundance. Palfy (Proc. Edinburgh Math. Soc. 41 (1998),
369-384) computes the abundance of the natural Nottingham quotients for
`t = log_p|G| <= 3p+1`:

- `a = 0` for `t <= p+1`,
- `a = floor((t-p)/2)` for `p+2 <= t <= 2p+1`,
- `a = p floor((t-2p)/2) + floor((t-p)/2)` for `2p+2 <= t <= 3p+1`.

Our computed class numbers match this formula exactly for p=3 and
`t = 2..10`. The first value beyond the published range is `t=11`, where
the class number is 219 and the abundance is 11, against a naive extension
of the formula giving 10.

| t | order exponent | classes | abundance |
|---|----------------|---------|-----------|
| 2 | 2 | 9 | 0 |
| 3 | 3 | 11 | 0 |
| 4 | 4 | 17 | 0 |
| 5 | 5 | 35 | 1 |
| 6 | 6 | 41 | 1 |
| 7 | 7 | 59 | 2 |
| 8 | 8 | 113 | 5 |
| 9 | 9 | 131 | 6 |
| 10 | 10 | 185 | 9 |
| 11 | 11 | 219 | 11 |

The class number is linear in the order exponent and in the abundance.
The growth question for the Nottingham tower is therefore exactly the
growth question for the abundance sequence `a(t)`.

### C enumerator for the Nottingham class numbers

GAP's class algorithm stalls on the matrix groups beyond order `3^11`. A C
program `/tmp/nottingham_c/nottingham_classes.c` enumerates the elements as
base-3 coefficient vectors, conjugates by the elementary generators, and
counts orbits with BFS. The inverse of `x -> x + x^i` uses the alternating
Catalan coefficients

    (-1)^n binom(n i, n) / (n(i-1)+1).

The program reproduces all GAP class numbers for order exponents `2..11`
(`9, 11, 17, 35, 41, 59, 113, 131, 185`), and the arithmetic checks
(inverse, fixed generators, associativity) pass at `t=13`.

New values: order exponent 12 gives 273 classes and abundance 14. The
abundance sequence `0,0,0,1,1,2,5,6,9,11,14` matches Palfy's formula up to
`3p+1=10` and exceeds its naive extension by one at exponents 11 and 12.
The growth of the abundance decides whether the Nottingham tower is
subexponential.

The C enumerator reaches beyond GAP. GAP did not finish the quotient of
order `3^12` in 30 minutes. The C program gives 339 classes at order
exponent 13, so the abundance is 18. The abundance sequence is now

    0, 0, 0, 1, 1, 2, 5, 6, 9, 11, 14, 18    (T = 2..13).

Linear continuation of Palfy's formula predicts 15 at `T=13`, while a
quadratic fit predicts about 17. The observed 18 is the first clear
deviation upward. The next value at `T=14` decides between linear and
quadratic growth of the abundance.

The C enumerator at order exponent 14 gives 441 classes and abundance 24.
The abundance sequence is

    0, 0, 0, 1, 1, 2, 5, 6, 9, 11, 14, 18, 24    (T = 2..14).

The successive ratios are 1.27, 1.29 and 1.33, and the effective polynomial
degree computed from the last two ratios is about 4. This is the first
regime where the abundance grows faster than the linear prediction of the
published formula. Order exponents 15 and 16 are running in the C
enumerator.

The splitting counts are `s_T = (k_T - k_{T-1})/2`,
`1,3,9,3,9,27,9,27,17,27,33,51` for `T=3..14`, in
`results/searches/nottingham/splitting_counts.csv`. The last ratios are
`27/17 = 1.59`, `33/27 = 1.22`, `51/33 = 1.55`. They have not settled.

`analyze_abundance.py` converts the class numbers to abundance and splitting
counts and prints local growth data. The local polynomial degree of the
abundance, `log(a_T/a_{T-1})/log(T/(T-1))`, is

    2.11, 2.77, 3.14, 3.88    (T = 11, 12, 13, 14).

It is rising. A polynomial abundance would have a bounded local degree. The
rise is evidence against polynomial abundance, but the range is short and
order exponents 15 and 16 are the next test.

The OpenMP enumerator gives the order exponent 15 quotient (order 3^15)
459 classes in 153 seconds on eight threads. The abundance is 25, so the
sequence continues `..., 24, 25`. The abundance ratio drops to 1.04, and
the splitting count drops from 51 to 9. This is a sharp fluctuation at
`T=15` (divisible by 3 and 5) and is consistent with a subexponential
trend, but one value is not enough. Order exponent 16 is running.

The OpenMP enumerator gives the order exponent 16 quotient (order 3^16,
43046721 elements) 657 classes in 505 seconds on eight threads. The
abundance is 37, so the sequence has jumped `24, 25, 37` at exponents
14, 15, 16. The splitting counts jump `51, 9, 99`. The abundance ratios
`1.04` then `1.48` show that the arithmetic of the order exponent dominates
the local trend. Curve fitting at this range is not meaningful. The next
step is a structural explanation of the splitting counts, not more values.

### Ramification criterion for the splitting classes

The split enumerator labels every class of `N_3(t)` by its lowest nonzero
degree `ram` and records whether it splits in `N_3(t+1)`. At `t=13,14,15`
the splitting classes satisfy the necessary condition

    ram = 1 - t  (mod 3).

For `t=13` this is the residue 0, for `t=14` the residue 2, and for `t=15`
the residue 1. The condition is not sufficient. Within the correct residue,
the split rate depends on the second break and on higher coefficients.
Examples: at `t=15`, ram 4 and ram 7 have no splits, ram 10 and ram 13
split completely. At `t=14`, ram 2 with second break 3 splits 9 of 24
classes, while second breaks 4 and 5 do not split.

The identity class always splits, because the level kernel is central of
order 3 and contributes three classes.

The raw class-by-class data are in `results/searches/nottingham/splits/`.
The necessary residue law is the first structural explanation of the
arithmetic oscillations in `s_t`.

At `t=16` the quotient has 657 classes, the base has 459, and 99 classes
split. This matches `(657-459)/2`. The splitting classes have ramification
`3,6,9,12,15`, all in the residue `1-16 = -15 = 0 (mod 3)`. The necessary
residue law is confirmed at `t=13,14,15,16`. The split data are in
`results/searches/nottingham/splits/nottingham_split_16.txt`.

The oscillation in `s_t` (`27,17,27,33,51,9,99`) is therefore a moving
residue selection: at each level the split classes are those whose
ramification lies in the residue class `1-t mod 3`, and the number of such
classes varies with the arithmetic of the level. The within-residue rate
depends on the second break and higher coefficients.

### Extended Nottingham tables and growth fits

The OpenMP enumerator extends the `p=3` table to order exponent 16 (657
classes, abundance 37). Reference times on eight threads are 22 seconds
at `T=14`, 51 seconds at `T=15` and 505 seconds at `T=16`. The density
falls from `0.4459` at exponent 11 to `0.3691` at exponent 16, and
`k/n^3` stays near `0.16`.

Fits on `n >= 5`: cubic abundance `R^2 = 0.986` with `a(17) = 43.4` and
755 classes, power law `n^3.27` with `R^2 = 0.983` and 44.2/53.3/63.6 at
n=17,18,19, and exponential `R^2 = 0.861` with `a(17) = 65.6` and 1123
classes. The fits are not conclusive. The local polynomial degree of the
abundance rises `2.11, 2.77, 3.14, 3.88` at n=11 to 14, and the
splitting counts oscillate with the arithmetic of n, `51, 9, 99` at
n=14,15,16. The `T=18` run at exponent 17 is the discriminating value.

The `p=5` table extends to order `5^9`: class numbers
`29, 49, 53, 73, 173, 193, 293` and abundances `0, 0, 0, 0, 1, 1, 2`.
The density falls to `0.392`. The abundance stays small, so the `p=5`
level-quotient class numbers grow nearly linearly in the exponent.

The ramification analysis in `splits/ram_analysis.out` confirms the
residue law at `t=13..16`. The split rate rises with ram: at `t=16`,
`54/90` at ram 3, `18/18` at ram 9 and `2/2` at ram 15. The counts by
ram have stable blocks (ram 4 is 54 at all four levels, ram 7 is 18),
which points to a recursive filtration formula. That formula, not curve
fitting, is the route to a proof of the growth.

### Palfy benchmark and the deviation sequence

Date: 2026-12-09.

The enumeration is now checked against Palfy's theorem, not only used
with its formula as a fit baseline. With `n` the order exponent, Palfy's
abundance is

    a(n) = 0                                     n <= p+1
    a(n) = floor((n-p)/2)                        p+2 <= n <= 2p+1
    a(n) = p floor((n-2p)/2) + floor((n-p)/2)    2p+2 <= n <= 3p+1

The computed values match exactly on the whole proven range, `p=3` at
`n=2..10` and `p=5` at `n=3..11`. The p=5 run at `T=12` (order `5^11`,
48,828,125 elements) gives 413 classes in 876 seconds on two threads.
The abundance is 3, equal to `floor((11-5)/2)`. The whole p=5 table
lies inside Palfy's range `n <= 16`, so it validates the enumerator and
the formula and does not extend the literature. The new data are the
p=3 values beyond `n=10`.

Beyond `n=10` the deviation from the continuation of Palfy's third
branch is `d(n) = a(n) - A(n)`:

| n | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|
| d | 1 | 1 | 4 | 7 | 7 | 16 |

with increments `1, 0, 3, 3, 0, 9`. The increments are exactly the extra
splitting classes divided by 8. From Hall's formula, `S_n - 9 = 8 d'(n)`
for odd `n` and `S_n - 27 = 8 d'(n)` for even `n`. The ramification
dumps confirm the extra split counts 24, 24, 72 at `t=13,14,16`, which
are `8` times 3, 3, 9. So the deviation is not a fitting artifact: it
counts classes that split beyond Palfy's baseline.

The increments follow a period-3 pair pattern: nonzero at `3m+1` and
`3m+2`, zero at `3m`, with the pairs `3, 3` then `9, 9` then `27, 27`.
The pair (13, 14) is observed. If the pattern continues, `d'(17) = 9`,
so `S_17 = 81` and `K(17) = 819`. The next values are `K(18) = 873` and
`K(19) = 1323`. The cubic fit gives 755 and the exponential fit 1123 at
`n=17`. The T=18 run decides the next term, and T=19 and T=20 test the
pattern.

The limit differs by reading. If the pair pattern is exact, the
deviation grows like `3^(n/3) = q^(1/3)`, so the level-quotient class
numbers grow polynomially in `q` with exponent 1/3 and the density tends
to 1/3. If the cubic-in-`n` fit is right, the class numbers are
polylogarithmic in `q` and the density tends to zero. Both are
subexponential. The computed range does not separate them.

Files: `palfy_check.py` and `palfy_check.out` reproduce the comparison
and the deviation table. `splits/ram_analysis.py` regenerates
`splits/ram_analysis.out` exactly from the stored split dumps.

### T=18 result and the density plateau

Date: 2026-12-09.

The T=18 run (order `3^17 = 129140163`) finished with **963 classes** in
2815 seconds on eight threads, RSS 129664 KB. The abundance is 56:
`K = 8*8 + 3 + 16*56 = 67 + 896 = 963`. Palfy's continuation gives
`A(17) = 22`, so the deviation is `d(17) = 34`, and the increment is
18, not the 9 that the period-3 pair pattern predicted.

The splitting count is `S_17 = (963-657)/2 = 153`, and the extra split
classes beyond Palfy's baseline (9 at odd `n`) are 144, which is `8`
times the increment 18. The identity extra `= 8 d'` continues to hold.

The three predictions are settled:

- cubic fit: 755 classes. Rejected by 963.
- period-3 pattern: 819 classes. Rejected by 963.
- exponential fit: 1123 classes. Closest, but overshoots by about 14
  percent.

The density `log K/(n log 3)` is 0.3691 at `n=16` and 0.3678 at `n=17`,
a decrement of 0.0013. The ratio `k/n^3` falls to 0.136 at `n=15`, then
rises through 0.160 at `n=16` to 0.196 at `n=17`. The cubic fit is
breaking down and the density is flattening near 0.37. This favors
`K ~ q^alpha` with `alpha` about 0.37, a polynomial class growth in the
group order with density bounded away from zero, over the
polylogarithmic fit. The pair pattern failure is the third case in this
project where a short-range arithmetic pattern did not extrapolate,
after the p=2 alternating recurrence and the cubic fit.

The T=19 run (order `3^18 = 387420489`) is running, expected to take
about three times as long. It tests whether the density stays near
0.37. The loop also has T=20 queued, but that run is much more
expensive and may be replaced by the cheaper p=2 extension.

Files: `abundance.csv` now ends at exponent 17, `palfy_check.out`
reproduces the full table and the status paragraph, and the benchmark
row for 2815 seconds is in `results/benchmarks.csv`.

### T=19 result and the oscillating density

Date: 2026-12-09.

The T=19 run (order `3^18 = 387420489`) finished with **1161 classes**
in 8075 seconds on eight threads, RSS 386176 KB. The abundance is 68:
`K = 8*9 + 1 + 16*68 = 73 + 1088 = 1161`. Palfy's continuation gives
`A(18) = 25`, so the deviation is `d(18) = 43` and the increment is 9,
down from 18 at `n=17`. The splitting count is `S_18 = 99`, and the
extra split classes beyond the baseline 27 are 72, which is `8` times
the increment 9. The identity extra `= 8 d'` continues to hold.

The density `log K/(n log 3)` is 0.3691 at `n=16`, 0.3678 at `n=17`
and 0.3569 at `n=18`. The last decrement is 0.0109, so the density is
not monotonically flattening. The split counts oscillate (`S_17 = 153`,
`S_18 = 99`), and the density follows them. The ratio `k/n^3` rises to
0.199 at `n=18`.

The absolute comparison with our tower is now decisive at this order.
The natural Nottingham tower has 1161 classes at `3^18`, against 3465
for the base-12 cloud tower. The natural tower is more than twice as
slow in absolute class number at the largest computed order. A `T=20`
run would take about nine hours with the current p=3 code, so the loop
was stopped after T=19 and T=20 was not run.

Files: `abundance.csv` ends at exponent 18, `palfy_check.out` reproduces
the table and the status paragraph, and the benchmark row for 8075
seconds is in `results/benchmarks.csv`.

### The p=2 level quotients as a cheap deviation probe

Date: 2026-12-09.

Palfy's proven range for the abundance is `n <= 3p+1`, which is only
`n <= 7` for `p=2`, while the quotient of order `2^21` has two million
elements. The `p=2` tower therefore reaches far beyond the proven range
at negligible cost. The enumerator accepts `p=2` and reproduces Palfy's
formula exactly on his range, which is an independent check.

The class numbers and abundances for order exponents 1 to 23 are in
`p2_abundance.csv`, built by `p2_abundance.py`. The abundance is
constant on the pairs `(2m, 2m+1)`, and at odd `n` exactly one class
splits. The deviation from Palfy's third branch is zero through `n=7`,
then

    1, 1, 6, 6, 13, 13, 30, 30, 49, 49, 90, 90, 117, 117, 212, 212

at `n = 8..23`. The ratio `a/n^3` rises from `0.015` at `n=8` to
`0.0225` at `n=22`, and `a/n^2` rises from `0.125` to `0.496`. A
cubic fit over `n=8..22` has `R^2 = 0.992` against `0.978` for an
exponential fit. The local polynomial degree oscillates between 2.25
and 5.51, so the law is still not determined.

A short-range alternating recurrence in the even-`n` split counts,
`S -> 2S - 2` then `S -> S + 6` (the values 14, 26, 32, 62, 68, 134),
fails at `n=20`, where `S=92` instead of the predicted 140. The p=2
sequence is another warning that the patterns are not yet asymptotic.

The point of the p=2 family is that it can be pushed to order exponents
25 to 27 with the current C enumerator, which is cheaper than p=3 at
exponent 18. The runs at `T=23,24` took 236 and 489 seconds on four
threads. It is the best empirical window on the abundance growth
beyond Palfy's range.

### Nottingham generator-set reduction fails

Date: 2026-12-09.

The OpenMP enumerator conjugates each element by the elementary
generators `e_i = x + x^i` for `i = 2..t`. A smaller conjugating set
would make the larger runs much cheaper, so we tested whether one
exists. The finite quotient is generated as a group by `e_2` and `e_3`
for `p=3`: a BFS in the group shows subgroup order `p^(t-1)` for
`t = 6..10` (orders 243, 729, 2187, 6561, 19683, all full). However,
the class count under the enumerator restricted to those two moves is
wrong. At `t=10` it gives 144 against the true 131, and at `t=12` it
gives 353 against 219.

No small fixed subset reproduces the full counts across `t=10..13`.
The set `{2,3,9,10}` matches 131, 185, 219 at `t=10,11,12` but gives
276 against 273 at `t=13`. The sets `{2,3,t-1,t}`, `{2,3,4,t}` and
`{2,3,4,5,t}` all fail. The full set `2..t` is required.

The lesson is that the orbit count is sensitive to the move set. The
moves used by the enumerator are bijections but are not the standard
conjugation by `e_i` alone, and the equivalence relation they generate
is only known to match the conjugacy classes for the full set. The
validated full-set enumeration is the one to use.

Files: `standalone/nottingham_gen.c` (arbitrary generator list) and
`standalone/nottingham_omp23.c` (the `{2,3}` test).

### C scan, spectrum, and the special lifting

Date: 2026-12-09.

**Fast enumerators.** `standalone/nottingham_p2.c` is a bitmask
enumerator for `p=2`. A series becomes a 64-bit mask, multiplication is
XOR of shifted masks, and the conjugation move is `y ^ y^i`. It
reproduces every known p=2 class number through T=24 and is about 30
times faster than the generic code: T=24 (order `2^23`) takes 16
seconds on four threads against 489 seconds. `nottingham_p2b.c` is the
same with a 64-bit visited bitset and has the same speed and lower
memory. `standalone/nottingham_fast.c` is the p=3 version with
precomputed inverse powers and binary exponentiation. Its move was
checked exhaustively against the reference for every element at T=8
and T=9, with zero mismatches, and it reproduces the class numbers 131,
185, 219, 273. The original OpenMP loop had a race on the shared loop
variables `i` and `k`, fixed with `private(i,k)`. The measured p=3
speedup at T=14 is only 1.2 times, because the tail computation
dominates there.

**C scan in the tower.** `scan_splitting2.c` is a single-pass version
of the splitting kernel: it stores the split count once per cocycle
using a ternary odometer, instead of evaluating it three times. It is
bit-identical to `scan_splitting` on a synthetic D=9, K=300 input and
3.7 times faster (0.66 s to 0.18 s). `cloud_tower_base12_cscan.g`
replaces the GAP `3^D` scan with this kernel and reproduces the
recorded path exactly through level 11: 35, 41, 43, 97, 291, 313, 603.
The dimension cap was raised to 13 and the tower was extended. It
reached level 19 (order `3^19`) with `k=6507`, `S=1520`, and then level
20 with `D=8` and 6560 cocycles. Caveat: this path diverges from the
headline base-12 value 4779 at `3^19`. The reason is that the C kernel
returns at most 256 minimal codes and the Fisher tie-break over the
sample chose a different child at level 18. The headline value remains
the full GAP scan path.

**TwoCohomology feasibility.** The tower calls `TwoCocycles` and
`TwoCohomology` at every level. The setup time is 11 s at `3^15`, 12 s
at `3^17`, 39 s at `3^18` and 59 s at `3^19`, so the cohomology is
feasible and needs no C kernel. The bottlenecks are the tail
collector and the Bhattacharyya tie-break.

**The constraint spectrum.** For each class C let `d_C` be the rank of
the span of its centralizer constraint vectors in `H^2(Q)`. This is the
rank of the restriction map on the cocycle basis. Classes with `d_C=0`
are forced: they split under every cocycle, so the forced count is a
hard lower bound on every lift's split count. `cloud_tower_base12_spec.g`
prints the rank histogram at each level. Data:

    s=5  [2,32]        minS 2
    s=6  [0,24,16]     minS 0
    s=7  [26,16]       minS 26
    s=8  [96]          minS 96
    s=9  [4,136,150]   minS 10
    s=10 [144,168]     minS 144
    s=12 [74,384,198]  minS 152
    s=13 [104,552,306] minS 122
    s=14 [0,74,792,342] minS 8
    s=15 [68,816,342]  minS 74
    s=16 [8,1008,360]  minS 8
    s=17 [1034,360]    minS 1034
    s=18 [1252,1720,492] minS 1520

The key result is level 17: 1034 forced classes, and the big split into
level 18 has `S=1034`. The jump from 1395 to 3465 classes is therefore
forced by the centralizer spectrum of the level-17 group, not by a bad
tie-break. No cocycle at that level can avoid it; the tower has to
diverge earlier. The old `forced` counter in the tower script checked a
narrower condition and read zero at all levels. The `d_C=0` count is the
correct invariant.

**The glue base.** The Nottingham quotient of order 729 is
`SmallGroup(729,34)` (center 3, derived 81, exponent 9), one of our
minimal-class bases. `spectrum_candidates.g` evaluated its minimal
lifts. The base has `D=5`, minimum split 0, no forced classes, and 72
minimal cocycles. Their children split into two types:

- type A: `D(E)=5`, forced 0, spectrum [0,24,18], next minimal split 2,
  next class number 49;
- type B: `D(E)=4`, forced 18, spectrum [18,24,0], next minimal split
  18, next class number 81.

The immediate class number is 43 for both. The recorded BC glue reached
49, so it chose a type A child. The cheap discriminator is the child's
`H^2` dimension, computable with `TwoCohomology` alone.

**Spectrum-guided glue.** `glue_spectrum_tower.g` screens candidates by
`D(E)` and then by forced count and next minimal split. Its path is

    41, 43, 49, 99, 153, 171, 273, 819

at `3^6` to `3^13`, exactly the recorded group-34 path. At level 12
with `k=273` the spectrum is [272,0,0]: every class is forced, so the
full split to 819 is forced at that group. The avoidance has to happen
at level 11 or earlier.

**Exact two-level rule.** `glue_spectrum_exact.g` evaluates every
minimal candidate's true next minimal split and chooses the minimum. At
the base and at level 7 the exact optimum coincides with the recorded
path: code 90 then code 27, forced 24, next minimal split 24. The early
glue was already two-level exact-optimal. The decisive exact test is
level 11, where the screened child becomes all-forced.

**Level-11 exact test: the glue path is dead.** `glue_exact_level11.g`
follows the screened path to the level-11 group (order 177147,
`k=171`, spectrum [50,120], 54 minimal cocycles) and evaluates all 54.
Every candidate gives the same child: order 531441, `k=273`, `H^2`
dimension 3, 272 forced classes, next minimal split 272, child
spectrum [272,0,0,0]. The minimum over all 54 is 272, not the 32
needed to match the natural tower. The resulting value at `3^13` is
`273 + 2(1+272) = 819`, against 339 for the natural Nottingham tower.
The natural step from exponent 12 to 13 has abundance 18, so
`339 = 273 + 66` with `66 = 2(1+32)`: it splits exactly 32 classes. No
minimal lift over the glue group reaches that sector. The 273-class
wall is not an artifact of the screened `D(E)` rule, because all 54
minimal lifts hit it. The glue path is dead at level 11, and the
natural `N_t` tower is the best continuation. The whole run took 169 s:
the screened levels and the level-11 scan about 90 s, and the 54 exact
candidates about 1.5 s each. The three-hour guard was not needed.

**Exact rebuild of the cloud tower.** `cloud_exact_tower.g` applies the
exact rule to the base-12 cloud tower from `SmallGroup(81,12)`, using
the same candidate cocycles. It reproduces the recorded path exactly:
35, 41, 43, 97 at levels 5 to 8. At level 6 (order 729, `k=41`) the
exact evaluation of all 256 minimal candidates found no child with next
split below 26, and at level 7 (order 2187, `k=43`) the minimum is 96.
The recorded Fisher choices were therefore already exact two-level
optimal at these levels. The early tower is not improvable by a better
tie-break; its growth is intrinsic to the available extensions and
their centralizer spectra.

**Two-dimensional central kernel.** `scan_r2.c` and `r2_scan.g`
enumerate all central extensions by `C_3^2` and compute the exact class
number from the ranks: `k(E) = p^2 + sum_C p^(2-s_C)`, where `s_C` is
the rank of the pairings of the class constraints with the two cocycle
components. At `SmallGroup(729,34)` (k=41, D=5, spectrum [0,16,24]) the
minimum is **81**, achieved at code 2322. It equals the lower bound
`p^2 + 16*3 + 24 = 81`, because the 16 rank-1 classes force at least
three classes each. The sequential two-step floor from the same base is
49. The central larger kernel is therefore worse by 32: the identity
contributes `p^2 = 9` central classes, while the sequential
construction pays less on the identity because the intermediate central
classes can fuse, and each class's rank is capped by its `d_C`. The
central-kernel lever is closed. A lower curve would require a
non-central or non-abelian kernel, where the identity preimage can be
fused by conjugation, or a coherent tower along the absolute class
number floor at each order.

**Absolute-floor continuation.** The class-number floor over the known
sector is 41 at order 729, 43 at 2187, 49 at 6561 and 99 at 19683. The
49-class group on the group-34 path has minimum next split 24, giving
99 at `3^9`; the 49-class group on the group-35 path has minimum 136,
giving 321. The recorded glue path 41, 43, 49, 99, 153, 171, 273
follows the floor from 729 through `3^12`. The D=6 and D=7 order-729
scans have finished. At D=6 the best two-level sum is 10 at group 229
(`S0=8`, next split 2), giving 65. Groups 218 and 221 have sums 66 and
42, giving 129. At D=7 the best sum is 26 at groups 216 and 225,
giving 97. Both are far above the 49-floor at `3^8`, so the floor is
confined to the D≤5 sector. The floor at `3^9` is therefore 99, and
the glue path is the floor path in the early range. The base-12 tower is at 291 and the natural Nottingham
tower at 131 at `3^9`, both above the floor. The failure at `3^13` is
the forced all-class split, not a floor issue.

**Algebraic-topological framing.** The splitting condition is the
vanishing of the restriction of the extension class to the centralizer,
`alpha in W_C^perp`, where `W_C` is spanned by the centralizer
constraints. The split set is the depth of the point `alpha` in the
subspace arrangement, and the degree-2 Quillen stratification is the
ambient structure. The natural Nottingham tower is a compatible
sequence of classes tied to the ramification filtration (Camina,
Klopsch, du Sautoy-Fesenko). The cloud-optimal choices are independent
and can jump strata. References checked: Jaikin-Zapirain (J. London
Math. Soc. 68 (2003), 699-711) for `r_n`, no linear growth, the
Nottingham quotients not answering Pyber, and the absence of a known
non-exponential pro-p group; Quillen stratification (Avrunin-Scott);
alpha-regular classes and covering groups (Karpilovsky, Higgs,
Haggarty-Humphreys). The open `r_n` question needs an all-quotient upper
bound, while the level quotients give only a subsequence lower bound.

**p=2 status.** The p=2 table now reaches exponent 29. The densities
fall from 0.4418 at n=20 to 0.3808 at n=28 and 0.3677 at n=29, close to
the p=3 value 0.3569 at n=18. The values are in the Nottingham section
and in `p2_abundance.csv`.

**True Nottingham quotients and the minimal-flat deviations.** The
split-target chain used earlier is not faithful. Matching class
numbers along a chain of split targets does not identify the groups.
The natural quotients were constructed independently as the left
regular action of the substitutions `x -> x + a_2 x^2 + ... + a_t x^t`
over F_3 (`cloud_selection/make_nott_perms.py`). The script writes the
elementary generators as permutations of the `3^(t-1)` coefficient
vectors, and GAP converts the permutation group to a pc group. The
true N9 has k=131 and strata {2:288, 10:216, 26:198, 82:18}, while the
reconstructed N9 had {2:216, 10:216, 26:126, 50:144, 82:18}. The true
quotients N6 to N12 are recorded in
`cloud_selection/true_quotients.csv` with their spectra, forced
counts, minima and strata.

The natural splits are 8, 26, 8, 26, 16, 26, 32 at N6 to N12, and the
true minimum splits are 0, 2, 8, 2, 16, 2, 8. The natural tower is
locally non-minimal at five of the seven levels, by a factor of four
at N7, N9 and N12. The deviation experiments at the true quotients
give the first exact improvements over the natural tower. At the true
N9 the S=2 and S=10 lookaheads both die at 819
(`[131,137,171,417,819]` and `[131,153,171,417,819]`). At the true N11
the S=2 lookahead gives 225 at `3^12` and a child with next split 8,
giving 243 at `3^13`, against 273 and 339 for the natural tower. At
the true N12 the minimum split is 8, giving 291 at `3^13`. Two exact
central C_p routes therefore beat the Nottingham value at `3^13`. The
N11 lookahead over all 108 minimal lifts selected code 11, child 225
and next split 8. Its greedy continuation gives 243 at `3^13` and 681
at `3^14`. The N11 route therefore wins at `3^12` and `3^13` and
loses at `3^14`, where the natural value is 441. The N12 route is the
open continuation: its 291-class group at `3^13` needs a next split
below 74 to beat 441 at `3^14`.

The base-12 lookahead tower is a cautionary counterexample. Choosing
the minimum next split among the top eight BC-tied cocycles improves
the headline at `3^14` and `3^15` (1017 and 1179 against 1209 and
1227), then loses at `3^16` (2241 against 1377) because the chosen
1179-class group has minimum split 530. Myopic minimization can
reverse itself, which is why the exact formulation is a dynamic
program on the flat menus rather than a one-step lookahead.

**Theory program: arrangements, split sequences and other spaces.**
The one-step menu is exact linear algebra. For `V = H^2(Q,F_p)` and
the split subspaces `W_C^perp`, the split set is constant on each flat
of the subspace arrangement, and the number of cocycles realizing a
flat follows from the Mobius function of the intersection lattice. The
menu of split values, their multiplicities and the minimum flat is
therefore a lattice invariant. The forced count gives the lower bound
`|S| >= forced`, the spectrum gives the average `sum_C p^(-d_C)`, and
the gap between the average and the minimum flat is the optimization
gain. A tower is a path through these menus, and
`k_n = k_0 + (p-1)(n + sum S_i)`. Palfy's abundance is a linear
functional of the same path sum. The exact optimization is the value
function `V(Q) = min_F [(p-1)(1+|S(F)|) + V(Q_F)]`. The transport
identity gives the independent certificate
`1 - BC = mass(S) - collision` and
`|S| <= (diam/(p-1)) sqrt(1-BC)`.

The map into the space of split sequences is the bridge to the wider
families. Subexponential class growth is exactly a sublinear partial
sum of the split sequence. The central C_p family has a small image,
constrained by the flats of the Nottingham arrangements. The families
with more free parameters are the module-valued kernels `F_p^r` with a
prescribed Q-action, where the orbit structure of the module controls
the fusion of the identity preimage; the weighted and vector-valued
Nottingham groups, where the weight sequence changes the ramification
splits; the affine unitriangular and congruence groups, where the
unipotent orbit structure is the parameter; the automaton and
wreath-recursion families, which parametrize self-similar groups
directly; and the Lie, orbit-method and representation-zeta pictures,
where the class numbers are orbit counts or zeta coefficients. The
first concrete checks are the arrangement-lattice verification at
729,34 and the true N9 to N12, the dynamic program over the flat
menus, and the non-abelian kernel tests. The abelian module scan is
closed by the bound below.

**Abelian module kernels are dominated.** The module-valued family has
explicit parameters: a character `chi` in Hom(Q,C_3), the Jordan type
of the action, and the cocycle class in `H^2(Q,M)`. The test at 729,34
(elementary abelian `Q/Phi(Q)` of rank 4, unipotent `F_3^2` module,
`H^2` dimension 6) makes the class-count functional computable on this
space. It also reveals a uniform obstruction. For an abelian kernel `M`
of order `p^r` with `r >= 2`, the `E`-classes over a class `C` of `Q`
are the orbits of an affine action of the centralizer on the coset
`Mx`. The number of affine orbits is at least the number of linear
orbits of the centralizer on `M`. The centralizer is a `p`-group, so
its orbits on `M` have size at most `p^(r-1)`, and the number of
orbits on `M` is at least `1 + ceil((p^r-1)/p^(r-1)) = p+1`. Summing
over the `k(Q)` classes gives `k(E) >= (p+1) k(Q)`. The central `C_p`
extension has `k(E) = k(Q) + (p-1)(1+|S|) <= p k(Q)`. Hence every
abelian kernel of dimension `r >= 2` has more classes than the central
`C_p` lift, for every cocycle. The base computation confirms it: the
unipotent `F_3^2` module at 729,34 gives 225 classes at order 6561 for
the zero cocycle and for the basis cocycles, against 43 for the
central `C_p` lift and 49 for the two-step. The abelian module-valued
space is closed for class-count minimization. The inequality uses
abelianness through the affine action on the coset, so non-abelian
kernels are not covered.

**Symbolic class validation and the continuous relaxation.** The
substitution law alone reproduces the class data used by the scans. At
degree 7 (order 729, `SmallGroup(729,34)`) `symbolic_classes.py` gives
41 classes with class-size multiset {1:3, 3:8, 9:6, 27:24}, identical
to GAP. At degree 8 (order 2187, the true N7) it gives 59 classes with
{1:3, 3:8, 9:6, 27:24, 81:18}, identical to GAP. The class side of the
symbolic calculus is therefore validated. The arrangement of a lift can
be exported as a text file (`export_n12_arrangement.g`) and handed to
`continuous_opt.py`, which relaxes the cocycle `alpha` to `R^D` with
the smooth mod-p penalty `e_C(alpha) = sum_w sin^2(pi alpha.w/p)` and
the objective `F(alpha;T) = sum_C exp(-e_C/T)`, optimises it with
L-BFGS-B under an annealing schedule, snaps to `F_p^D` and checks the
exact split count. The transport diagnostic reports the soft class
number, the Bhattacharyya coefficient and the bound. This is the chain
from the symbolic class calculus to continuous optimisation. The first
run on the true N12 arrangement (272 classes, D=6) found the exact
minimum split 8 in all four restarts in 12 seconds, without
enumerating the 360 minimal cocycles of the scan. The transport
diagnostic at that cocycle gives k(C)=291 and BC=0.999788. One caveat:
the smooth objective's continuous minimum can lie in the complement of
the periodic flats, so the smooth value is not the exact count; the
lattice snap and exact check certify the result. The cohomological
side, the child's `H^2` via the extension spectral sequence, remains
to be implemented before the relaxation can replace the sweeps at
depth.

**Running at the time of writing.** The true N12 S=8 and S=32 minimal
lifts are being swept in eight parallel shards. The best splits found
so far are 50 (S=8) and 26 (S=32), both giving 393 at `3^14` against
the natural 441. The N11 deviation path is 219, 225, 243, 681. The
N12 lookahead's first S=8 child gives 291, 393 at `3^13`, `3^14`. The
base-12 lookahead tower reached level 16 with `k=2241` and was
stopped. The D=6 and D=7 floor scans finished with best two-level
values 65 and 97, so the 49-floor is confined to the D≤5 sector. The
N12 arrangement export and the first continuous-optimisation run are
in progress. All runs have wall-time guards and write their output to
`cloud_selection/`.

### Exhaustive 4-state binary automaton screen

All `4^8 * 2^4 = 1,048,576` machines were screened in 1274 seconds on
eight shards. 882,345 have growing level orders. The maximum level-3
order is 128 and the maximum level-3 class number is 20. The best
nontrivial pattern is the familiar `2, 8, 128` quotient with classes
`2, 5, 20` and `eta3 = 0.5`. No 4-state machine produces a larger quotient,
so the 4-state space is too small to test the growth question. The
Grigorchuk group needs its fifth trivial state. Results are compressed in
`results/searches/automata_4state/`.

### Subgroups and stabilizers do not lower the exponent

Subsets of the standard generators generate either the whole group or a
finite subgroup. The level-1 stabilizer tower of the Grigorchuk group has
orders `1,4,64,2048,2097152`, class numbers `1,4,25,86,1100`, exponents
`1,0.661,0.356,0.368`, and density `0.481` at level 5. The level-2
stabilizer has orders `1,16,512,524288`, class numbers `1,16,104,2168`,
exponents `1,0.540,0.438`, and density `0.583`. Both are at or above the
full tower. The subgroup route does not produce slower class growth.

### Reverse-engineering the lift recursion for class growth

Date: 2026-12-09.

The design target is a pro-p tower whose class numbers grow
subexponentially in the order exponent. The lift recursion

    k(E) = sum over classes C of Q of (number of orbits on the fibre
           over C under the preimage centralizer)

is the control mechanism. At each level a class of Q either lifts to
one class or splits into several classes. A tower with slow class growth
must keep the number of splitting classes small at every level. The
experiments below test the extremal families.

#### Lamplighter exact formula

For `L_n = C_p wr C_{p^n}`,

    k(L_n) = sum_{r=0}^{n} phi(p^r) * N_p(p^{n-r}),
    N_p(m) = (1/m) * sum_{d | m} phi(d) * p^(m/d).

For `p = 2` this gives `k(L_2) = 13`, `k(L_3) = 56`, `k(L_4) = 4192`
and predicts `k(L_5) = 134224064`. The first two values and the level-4
value were verified by GAP class computations. The identity shift
dominates, `N_p(p^n) ~ p^(p^n) / p^n`, so

    log_p k(L_n) ~ p^n,    log_p |L_n| = p^n + n,

and the density tends to 1. Permutation modules with a long cyclic
action produce necklace orbits and are excluded.

Files: `results/searches/lamplighter/README.md`.

#### Maximal class main line for p = 3

The coherent maximal class tower with pc presentation

    F_1^3 = 1,
    F_j^3 = F_{j+2}^2 F_{j+3}     (2 <= j <= n-3),
    F_{n-2}^3 = F_n^2,
    F_{n-1}^3 = F_n^3 = 1,
    [F_j, F_1] = F_{j+1}          (2 <= j <= n-1),
    [F_n, F_1] = 1,
    [F_j, F_i] = 1                (2 <= i < j <= n)

has class number

    k(G_n) = 3^(n-2) + 8,   n >= 3.

This was verified exactly for `n = 3, ..., 12` (order `3^12 = 531441`
at the last level). The growth is asymptotically maximal,
`k(G_n) ~ |G_n| / 9`. The main line is the unique infinite path in the
maximal class tree for `p = 3`.

#### SmallGroups trees and Poland's theorem

All maximal class groups of order `3^n`, `n <= 7`, were classified from
the SmallGroups library. The minimal class numbers at levels 3 to 7 are
`11, 17, 19, 41, 107`. The minimal groups do not form a coherent
sequence, the groups with `k = 19` at level 5 have no maximal class
descendant at level 6, and the only infinite path is the main line with
`11, 17, 35, 89, 251`.

Poland's theorem says that abundance zero forces maximal class and
order at most `p^(p+2)`. This explains the observed pattern. For
`p = 5` the abundance-zero chain is coherent through level 7
(class numbers `49, 53, 73, 77`), and level 8 forces abundance at least
one, so `k >= 193`. For `p = 7` the chain is coherent through the
computed levels 4 to 6 (`97, 103, 145`), and the Poland threshold is
level 9. Along the `p = 3` main line the abundance after the threshold
is `1, 4, 14, 44, 135, 408` for levels 6 to 11, which is exponential.

The p = 5 tree also branches. At level 6 there are 39 maximal class
groups with class numbers `73, 169, 649`, and all three values have
children at level 7. The `a = 0` groups at level 7 (24 groups, `k = 77`)
descend from the `a = 0` groups at level 6.

Files: `results/searches/maximal_class/README.md`,
`mainline3.g`, `smallgroups_stats.g`.

#### Coclass graph generation past Poland's threshold

GAP's pc-group function `Extensions(G, M)` constructs all extensions of
`G` by an elementary abelian module `M` using the pc 2-cohomology. For
the trivial one-dimensional module over `F_p`, this enumerates all
central extensions by `C_p`. A maximal class descendant of order
`p^(n+1)` is exactly a central extension of class `n`. This gives a
descendant generator beyond the SmallGroups library.

For `p = 3`, all six maximal class groups of order `3^7` were extended.
Only the main-line group `SmallGroup(2187,386)` has maximal class
extensions. It has 54, with class numbers `305` and `737`. The 36
groups with `k = 305` have no level-9 maximal class descendant. Hence
the unique infinite maximal class tower over `F_3` is the main line and
`k(G_n) = 3^(n-2) + 8`.

For `p = 5`, a cocycle sampling scan of all 99 maximal class groups of
order `5^7` found exactly five capable groups:

```
id     k      abundance   level-8 child class numbers
1287   3149   32          3169, 3649, 15649
1290    749    7          769, 1249
1301    269    2          289, 769
1308    269    2          289, 769
1374     77    0          193
```

The abundance-zero chain survives Poland's threshold through id 1374.
The full child enumeration of id 1374 gives 3125 extensions and 2500
maximal class children, and every child has `k = 193`, the minimal
possible value at level 8, with abundance one. The other capable groups
have higher abundance.

Every level-8 child in the table was tested at level 9 by taking a
basis of its cocycle space and constructing the extension for each
basis vector. All are terminal. The `k = 193` group at level 8 has a
10-dimensional cocycle space, but every basis cocycle gives an
extension of class 7, not 8. The same holds for `k = 289, 769, 1249,
3169, 3649, 15649`. The class-8 condition is linear in the cocycle, so
basis testing is complete. The `p = 3` main-line level-8 group is the
control: five of its ten basis cocycles give class 8, and the full
enumeration finds 54 class-8 extensions.

The minimal class number at level 8 is therefore attained by a
terminal group, and the infinite path, if it exists, must pass through
a rare child type not found by sampling. The data are in
`capability_p5_level7.csv`.

The pattern is that the minimal class number at each level is attained
by terminal groups, and every surviving path has to move to higher
abundance.

### The p = 5 mainline

The cohomology of `SmallGroup(5^7,1287)` is five-dimensional. A basis of
the cocycle space with positions `1, 3, 4, 7, 9` maps isomorphically to
`H^2`. Enumerating all `5^5 = 3125` cohomology classes systematically
found capable children immediately. The mainline cocycle is

    (2, 0, 0, 0, 1)

in that basis. It gives a level-8 group with `k = 15649` and abundance
`162`, a level-9 group with `k = 78149` and abundance `813`, and a
level-10 group with `k = 78649` and abundance `818`. The abundance
sequence along the mainline is

    32, 162, 813, 818

at levels 7, 8, 9, 10. The first jump is by a factor of five. The
second is nearly flat, an increase of less than one percent. The
density `log_5 k(G_n)/n` is `0.715, 0.750, 0.778, 0.700`. It rises
through level 9 and falls at level 10.

The level-10 value is a lower bound on the mainline, because the
systematic scan records the first capable child in each shard. The
plateau does not continue. A complete test of all `5^4 = 625`
cohomology classes of the `k = 78649` group found zero class-10
extensions. The group is terminal at level 11, so the sequence
`32, 162, 813, 818` is a terminal side branch, not the infinite
mainline.

The true level-10 mainline group is a different capable child of the
level-9 group, presumably with a larger class number. The low class
numbers are again terminal, as at the lower levels. The maximal class
mainline remains exponential in every branch tested.

The coefficient pattern is structured. The curves `(2,0,x,0,1)` give
capable children with `k = 3649` and level-9 class numbers `3749` or
`6149`. The mainline is the `x = 0` case with `k = 15649`.

Files: `systematic_descendants.g`, `README.md`.

Files: `extensions_search.g`, `README.md`.

#### Coclass two and growing derived length

Shalev's proof of the coclass conjectures bounds the derived length of
finite p-groups of fixed coclass r by a function g(p,r). Growing derived
length in a fixed-p tower therefore requires infinite coclass.

Coclass two still produces non-metabelian few-class groups. At order
`3^7` there are 60 coclass-two groups of derived length three, and 13 of
them have `k = 43`. The maximal class mainline at this order has
`k = 251`, and the smallest maximal class group has `k = 107`. This is
the Kovacs--Leedham-Green phenomenon at a computable order.

The small class numbers do not survive. The group id 232 with `k = 43`
has 54 coclass-two children at order `3^8`, all with `k = 49`, and all
54 types are terminal at level 9. The group id 247 with `k = 123` has
children with `k = 129, 177, 321`. All 108 types with `k = 129` are
terminal. A `k = 177` type is capable. Its children have `k = 195` and
`k = 339`. The `k = 195` child has derived length three and is terminal
at level 10. The `k = 339` child is the surviving mainline, with density
`0.589`. A `k = 321` type is also capable, with children `339, 483, 915`.

The pattern is the same as in maximal class. The minimal class numbers
belong to terminal non-metabelian branches, and the surviving mainline
settles at a higher class number with positive density.

For fixed p and coclass, the metabelian cube-root bound applies to the
metabelian branches and Shalev's theorem bounds the derived length of
the non-metabelian ones. The computed coclass-two mainline has density
near 0.6. Finite coclass does not give subexponential growth.

Files: `results/searches/coclass2/README.md`.

#### Restricted Nottingham groups: a new infinite coclass family

The Nottingham group with degrees restricted to `i = 1 mod k` is closed
under composition, because every increment `j-1` is divisible by `k`.
The result is a new family of infinite coclass pro-p groups. At `k = 1`
it is the full Nottingham group.

The class numbers were computed with a C enumerator
(`results/searches/restricted_nottingham/restricted_nottingham.c`) that
restricts the coefficient space and uses the same truncated composition
and inverse-generator formulas. The `k = 1` case reproduces the known
Nottingham values `17` at order `3^4` and `41` at order `3^6`.

For `k = 2` the allowed degrees are `3, 5, 7, ...`. The densities
`log_3 k / m`, with `m` the number of allowed degrees, are

```
m:     3     4     5     6     7     8     9     10    11    12    13
dens:  0.728 0.645 0.647 0.564 0.531 0.538 0.494 0.476 0.446 0.426 0.408
```

The class numbers match the full Nottingham class numbers at the same
order exactly. At orders `3^12` and `3^13` both have class numbers
`273` and `339`, and the abundances `0,0,1,1,2,5,6,9,11,14,18` for
`m = 3..13` are the full Nottingham abundance sequence. The restricted
subgroup is a different infinite coclass group with the same
class-number growth, not an improvement. The densities are the full
Nottingham densities, continuing to `0.369` at order `3^16` and still
above `1/3`.

The `k = 3` family has higher densities, about `0.70` to `0.92`. The
`k = 4` and `k = 5` families reproduce the `k = 2` class-number
sequence after the first levels.

The conclusion is that the restricted Nottingham subgroups do not
cross the cube-root barrier. The construction is recorded as a
structural example of a new infinite coclass group, not as a route to
subexponential class growth.

Files: `results/searches/restricted_nottingham/README.md`.

#### Vector-valued Nottingham groups and the GGS level-4 test

The Nottingham group over `F_q`, `q = p^d`, has level kernel `F_q` and
unit group `F_q^*` acting transitively on the nonzero scalars. This was
tested as a representation-theoretic construction. The class numbers
were computed with a field-arithmetic C enumerator
(`results/searches/vector_nottingham/nottingham_fq.c`). The prime field
case reproduces the known values `17` and `41`.

For `q = 9` the densities `log_p k/(d(t-1))` are `0.763, 0.708, 0.718,
0.711, 0.692` at orders `3^6` to `3^14`. For `q = 27` they are `0.802,
0.847, 0.808` at orders `3^9` to `3^15`. The field construction is
worse than the prime-field Nottingham, whose densities are near `0.5`.
The larger kernel multiplies the class number faster than the larger
unit group merges orbits. The construction does not force
subexponential growth.

The GGS scan contains a separate self-similar lead. The Gupta-Sidki
type on the ternary tree has orders `3, 81, 19683, 3^23`, classes
`3, 17, 99`, and per-level exponent `eta3 = 0.3208`, below `1/3`. The
standard automaton is `a = (1,1,1) sigma` and `b = (a,a,b)`, with
`sigma` the 3-cycle. The FR machine is
`FRMachine(["a","b"], [[[],[],[]],[[1],[1],[2]]], [(1,2,3),()])`.

The level-4 quotient was computed: order `3^23 = 94143178827`, class
number `14475`. The per-level exponent is

    eta4 = log(14475/99)/log(3^14) = 0.3241,

essentially the same as `eta3`. The global density at level 4 is
`log_3(14475)/23 = 0.379`. The Gupta-Sidki group beats the cube-root
exponent per level but the exponent is stable, not decaying. It is
exponential with density about `0.32`, not subexponential. It is a
counterexample to a universal `1/3` law for non-binary branch groups.

All 27 machines with the odometer `a=(1,1,1)sigma` and the sections of
`b` in `{identity, a, b}` were scanned through level 3. The best
`eta3 = 0.32075` is attained by six machines, all section variants of
the Gupta-Sidki group. The next value is `0.34842`, the
Fabrykowski-Gupta type. The Gupta-Sidki level-4 exponent is `0.3241`,
slightly above `eta3`. The small ternary family has no decaying
exponent.

The FR package's built-in `GuptaSidkiGroup` is a different
normalization, with level orders `3^7` and `3^19` and level-4 class
number `18091`, giving `eta4 = 0.434`. It is not the standard
Gupta-Sidki automaton.

The section set was widened to words in `a` and `b`, giving 512
machines. The scan found 114 machines with `eta3 < 0.3208`, but the
lowest values are small-level transients. The machine
`b = (ab, a, ab^-1)` has `eta3 = 0.183` and `eta4 = 0.451`. The machine
`b = (ab, a, a)` has `eta3 = 0.290` and `eta4 = 0.545`. The
Gupta-Sidki group remains the best at `eta ~ 0.32`.

Files: `results/searches/ggs/gs3_scan27.out`,
`results/searches/ggs/gs3_wide.out`,
`results/searches/ggs/slow_candidates.out`.

Files: `results/searches/vector_nottingham/README.md`,
`results/searches/ggs/README.md`.

#### Affine unitriangular and congruence groups

The split affine group of `UT_d(F_p)` by its natural module is
`UT_{d+1}(F_p)`. Its class numbers grow with density about one half:

    p=2:  UT_3 2^3 k=5,  UT_4 2^6 k=16,  UT_5 2^10 k=61,
          UT_6 2^15 k=275, UT_7 2^21 k=1430,
    p=3:  UT_3 3^3 k=11, UT_4 3^6 k=57,  UT_5 3^10 k=361.

Non-split affine extensions of `UT_3(F_p)` by its natural module were
enumerated over the SmallGroups library. For `p = 2` there are 8
extensions with class numbers `13` and `16`, minimum 13. For `p = 3`
there are 8 extensions with class numbers `41` and `57`, minimum 41.
The minima equal the global minima for these orders. The construction
needs about `d` generators at dimension `d`, so it does not give a
finitely generated pro-p tower.

Sylow p-subgroups of `SL_2(Z/p^n)` have orders `3^4, 3^7, 3^10` and
class numbers `17, 59, 185` for `p = 3`, and orders `5^4, 5^7` and
class numbers `49, 269` for `p = 5`. The density approaches one third.
For `SL_3` the values are `74` at order `2^11`, `446` at order `2^19`,
and `523` at order `3^11`.

Files: `results/searches/maximal_class/affine_search.g`,
`ut_sl.g`.

#### Augmentation affine groups

For a finite p-group `Q` the group `(I/I^k) x Q` acts by affine
transformations on the truncated augmentation module, and the
conjugation action of `Q` on the kernel is the left multiplication of
the group ring. For the Heisenberg quotient `Q = SmallGroup(27,3)` the
augmentation filtration is

    dim I = 26, dim I^2 = 24, dim I^3 = 20, dim I^4 = 16.

The group `(I/I^3) x Q` has module dimension 6, order `3^8`, and class
number 417. The density is `log_3(417)/8 = 0.685`, much larger than the
Gupta-Sidki value 99 at order `3^9`. The centralizer spectrum is

    [[243, 5184], [729, 1296], [6561, 81]],

so 79 percent of the elements have centralizer 243 and the Fisher
weight of those elements is `1 - 243/6561 = 0.963`. The group-ring
conjugation action produces too many classes. Files:
`results/searches/augmentation_affine/`.

#### Cloud-guided central C_p tower

Date: 2026-12-09.

For a central extension by `C_p` the lift recursion is exact. Let
`alpha` be in `H^2(Q,F_p)` and let `b_alpha(q,r)` be the commutator
pairing on lifts. A class `C` with representative `q` lifts to one
class if and only if `b_alpha(q, C_Q(q))` is nonzero, and to `p`
classes otherwise. With

    S(alpha) = { C != 1 : b_alpha(q_C, C_Q(q_C)) = 0 },

the class number is `k(E) = k(Q) + (p-1)(1+|S|)`. The cloud is
parametrized. Classes outside `S` keep their centralizer and their
element fraction. Classes inside `S` move to centralizer `p c_C` with
the same element fraction. The identity class contributes `p` central
classes. The Fisher overlap satisfies `1 - BC =` the element mass of
`S` plus collision terms, so the class cost is the cardinality of `S`
and the Fisher deficit is its mass.

**Headline.** The best tower, from `SmallGroup(81,12)`, is the slowest
exponential found here: `k_n` is asymptotic to `k_0 |G_n|^0.30`, with
exponents `0.456`, `0.497` and `0.578` for the alternatives. At order
`3^6` it reaches `k = 41`, the absolute minimum class number among all
504 groups of that order. The r-window minimum growth rises with the
window length, so the exponential is robust. The construction gives a
quantified slow exponential, not a subexponential group.

The collected cocycle tails are linear in the cocycle vector, so the
scan over all `p^D` cocycles is linear algebra over `F_p^D` with no
class computation. The evaluator was checked against
`ConjugacyLiftProfile` on all 26 cocycles of the order-81 quotient.

The tower starts at the Gupta-Sidki level-2 quotient, order `3^4`,
class number 17. At each level the scan minimizes `|S|`, excludes the
zero cocycle, breaks ties by the largest Bhattacharyya overlap, and
keeps the generator rank at 2. The class numbers at order exponents
`s = 4..19` are

    17, 35, 41, 43, 81, 99, 297, 555, 801, 819, 1449, 2187, 3249,
    4707, 6489, 13563.

The per-level factor after level 13 is `1.77, 1.51, 1.49, 1.45, 1.38, 2.09`, matching
`1 + 2(1+|S|)/k`. The splitting fraction over the same levels is
`0.383, 0.254, 0.242, 0.224, 0.189, 0.545`. The apparent five-level
decline ends with the jump at level 18, so the fraction fluctuates
around a positive value and the exponential reading is the better fit.
The density over levels 13 to 19 is
`0.470, 0.473, 0.467, 0.460, 0.453, 0.444, 0.456`. The near-perfect
lift at level 12 to 13 (`S = 8`, `BC = 0.9999956`) is a transient.

Module lifts with trivial kernel `F_p^d` are worse. For `d = 2` on the
order-81 quotient the minimum over all 728 cocycles is 105 at order
729. For `d = 3` on the order-243 quotient a sampled search over the
`3^12` cocycles gives 273 at order 6561, with no transitive fibre. The
identity class costs `p^d`, and classes with cyclic self-centralizer
never lift transitively.

Conclusion: the central `C_p` tower is optimal at every level within
the family. The splitting fraction fluctuates around a positive value
and the tower is exponential over the computed range. A subexponential
custom group needs either a quotient family with no cyclic
self-centralizer and enough cohomology to make `S` vanish at almost
every level, or a module family whose translation images generate the
module on every fibre.

Files: `results/searches/cloud_selection/README.md`,
`cloud_tower_fast.g`, `module_dim3_order243.g`.

#### Option A: cohomological capacity

The capacity route asks for quotient groups with enough `H^2` that the
splitting set becomes small at every level. A scan of all groups of
order `3^4`, `3^5` and `3^6` gives the landscape of class number
against `D = dim H^2(Q,F_3)`. Selected forced-free groups are

    SmallGroup(81,12):   k=33,  D=7,  rank 3
    SmallGroup(243,58):  k=35,  D=7,  rank 3
    SmallGroup(243,37):  k=51,  D=9,  rank 3
    SmallGroup(729,297): k=57,  D=9,  rank 3
    SmallGroup(729,469): k=89,  D=12, rank 4
    SmallGroup(729,425): k=153, D=13, rank 4

The best rank-2 forced-free group is `SmallGroup(729,34)` with
`k=41` and `D=5`.

The C scanner `scan_splitting.c` enumerates all `p^D` cocycles and
returns a spread of minimisers together with near-minimisers at
excesses `e = 1, 2, ...`. It was validated against
`ConjugacyLiftProfile` on the order-729 level: minimum 0, 486
minimisers, same minimising cocycle.

The Fisher tower from `SmallGroup(81,12)` is the best long-run tower
so far. Its class numbers at `s = 4..19` are

    33, 35, 41, 43, 97, 291, 313, 603, 657, 963, 1209, 1227,
    1377, 1395, 3465, 4779.

The density declines from `0.492` at `s=10` to `0.388` at `s=17`,
then returns to `0.412` and `0.405` after a strong split. The capacity
stays between 5 and 8, with repeated `S=8` lifts at `s=14` and `s=16`.

The fixed capacity-guided run from `SmallGroup(729,469)` has class
numbers `89, 91, 97, 131, 329, 987, 1041, 1203, 1209, 2139, 6417` at
`s = 6..16`, with `D = 12, 11, 10, 9, 8, 10, 9, 9, 8, 7, 11` and a
near-perfect lift `S=2` at `s=13`. The lift is followed by a collapse:
`S=464` at `s=14` and an all-split `S=2138` at `s=15`. By `s=16` this
tower has `k=6417`, against `1377` for the base-81,12 Fisher tower.

Maximising child `H^2` alone is not reliable. On base 81,12 it chose
high-capacity children that later split heavily (`S=624` at `s=12` and
`S=2000` at `s=14`) and reached `k=2649` at `s=14` against `1209` for
the Fisher tower. The Fisher overlap is the better tie-break. In the
spectral sequence the capacity obeys `D(E) = D(Q) - 1 + c`, with
correction `c=0` in the good phase and positive after an all-split
level, so the capacity erodes and recharges in cycles.

The capacity has an exact spectral-sequence formula. For a central
extension by `C_p`,

    dim H^2(E) = D(Q) - 1 + dim ker(alpha cup -) + e,

with `e` in `{0,1}` and the cup product taken from `H^1(Q)` to
`H^3(Q)`. The correction is the sum of commutator capacity (the kernel)
and power capacity (`e`). On `C_3^2` the alternating classes have
correction 2 and the power classes 1. On `SmallGroup(81,12)` every
sampled maximal-correction cocycle has vanishing power coordinates.
The joint `(S,c)` distribution on 81,12 over 400 samples is
`(0,0):225`, `(0,1):10`, `(8,0):154`, `(8,1):2`, `(8,3):2`,
`(32,1):7`. The capacity-floor selection held `D=7` at levels 4 and 5
and then eroded at level 6 even with excess `e <= 2` allowed. The full
floor run follows the max-D capacity path exactly, with class numbers
`1971, 2649, 6651` at `s=13,14,15`, against `963, 1209, 1227` for the
Fisher tower. Maintaining the floor does not rescue the path. A
universal split-capacity trade-off is false, because the Heisenberg
extension of `C_3^2` has `S=0` and maximal correction `c=2`. A
negative proof of subexponential growth must therefore use the tower
structure, or a lower bound on the density of positive-correction
cocycles along every path.

The lookahead tower chooses among the class-optimal lifts by the
minimum splitting set `S1` of the child. The two-level class cost is
`k(Q) + (p-1)(1+S0) + (p-1)(1+S1)` and `S0` is fixed among the
minimisers. The narrow run on base 81,12 gives class numbers
`297, 523, 577` at `s=10,11,12`, against `313, 603, 657` for the
Fisher tower. It then chose a child with `S1=432` at `s=11`, because
only 4 of the 256 optimal lifts were tried, and jumped to `1443` at
`s=13` against `963` for the Fisher path. Widened and stride-sampled
reruns with up to 32 candidates are in progress.

The beam keeps three distinct group paths, scored by
`k(E) + (p-1)(1+S1)`. It ties the Fisher tower through `s=7`, wins at
`s=8..11` with class numbers `65, 195, 201, 475` against
`97, 291, 313, 603`, ties at `s=12` with `657`, and then loses at
`s=13..16` with `1251, 2025, 2619, 4401` against `963, 1209, 1227,
1377`. The split delay is bounded by about four levels. Future-oriented
selection cannot convert the delay into a persistent gain, and the
simple greedy Fisher tower remains the best long-run tower at density
`0.388`. The sawtooth is robust under both one-step lookahead and beam
search.

Two exhaustive probes test the design question directly. All 256
returned optimal children of `SmallGroup(81,12)` have child minimum
splitting exactly 2, so no zero-splitting child exists. All 256
returned optimal children of the order-729 Fisher group have child
minimum splitting exactly 26, so that jump is forced by the group's
centralizer hyperplane arrangement, not by sampling. Bounded splitting
would suffice for subexponential growth (`k_n = O(n)` and `eta -> 0`),
so the design target is a family with uniformly bounded forced
minimum. The conditions are no cyclic self-centralizer, a pairing that
avoids the centralizer hyperplanes, and a child whose centralizer
arrangement stays in the good region. The probes show the third
condition fails along the explored paths, with the forced minimum
growing `2, 26, 96, 144, 530, 890`.

The full trade-off map over all 2186 cocycles at the order-729 level
has exactly three values: `(S0,S1) = (0,26)` with 486 cocycles,
`(8,18)` with 1458, and `(40,2)` with 242. The two-level sum `S0+S1`
is 26 for the first two rows and 42 for the third. The minimum over
all cocycles is 26, achieved both by the class-minimal lift and by the
capacity-investing lift. The reset `(40,2)` is worse over two levels.
This is a two-level conservation law: the split cannot be reduced
below 26, it can only be moved between the current and next level.
The 0-to-8 exchange is exactly neutral, paying 8 now to save 8 next.
The conservation is the mechanism behind the sawtooth and rules out
redistribution between two consecutive levels as a way around the
forced jump.

#### Transport geometry of the lift

The element cloud is the probability measure on the centralizer line
with mass `1/c` on each class of centralizer `c`. Its first moment is
the class number. The exact lift is the pushforward under the monotone
map `T(c) = pc` on the splitting set and `T(c) = c` outside it. Hence
the class increment is the Wasserstein-1 cost,

    k(E) - k(Q) = W1(P_Q, P_E) = (p-1)(1+|S|),

and every moment obeys `M_m(E) = M_m(Q) + (p^m-1) sum c_C^{m-1}` over
the split classes. The first capacity sum is the class cost, the second
is the variance load. The moved Fisher mass is `sum 1/c_C`, and the
Fisher deficit is the moved mass minus the collision gain.

`cloud_transport.py` recovers the split classes from the parent and
child clouds alone and verifies all identities on the 15 lifts of the
base-12 Fisher tower. The reconstruction is exact, `W1 = dk` to machine
precision, and the second moment recursion holds to `1e-13`. The
profile is in `tower_base12_fisher_transport.csv`. The cloud alternates
between cloud-preserving lifts, which move a microscopic mass, and
splitting lifts, which move up to the whole cloud. The entropy of the
element cloud alternates between about `0.39` and `1.0` nats, exactly
on the same schedule. Raw KL is infinite on every splitting lift, since
mass moves to previously empty shells. Jensen-Shannon is the finite
symmetrized divergence. In centralizer fractions the transport cost
decays by orders of magnitude while JSD stays between `0.02` and
`0.5`. The cloud shape does not converge to a fixed point, it
oscillates.

The two-level conservation is a transport budget. At the order-729
critical group the class-optimal rows `(0,26)` and `(8,18)` both have
total `a0+a1 = 28`, hence a W1 budget of `56`, and both have total
moved mass `0.549611`. The `(40,2)` row has budget `88` and mass
`0.999543`. The split can be timed differently over two levels but
neither the transport budget nor the Fisher mass can be reduced.

Telescoping the lift formula gives `k(F) = k(Q) + (p-1)(2+S0+S1)`, so
the two-level split sum is exactly the final class number,
`S0+S1 = (k(F)-k(Q))/(p-1) - 2`. The class-budget conservation is the
additivity of the lift formula, not an independent invariant. The
nontrivial content is that different intermediate groups achieve the
same minimum final class number and share the final cloud and the
moved-mass and C1 sums. With a kernel `C_p^r` the identity is
`k(F) = k(Q) + (p-1)(r + sum S_i)`, so the r-level optimization is a
single minimization over central extensions with kernel rank r. The
split schedule is a factorization of the chosen extension and does not
affect the class cost. The kernel rank is the parametrization of the
path, and the minimum final class number is the bound at that rank.

The enumeration of all 2186 cocycles also shows that the endpoint is
unique. Both class-optimal profiles produce the same cloud at order
6561, with `k = 97` and shells `27:2916, 81:2916, 243:648, 729:36,
2187:36, 6561:9`. The `(40,2)` profile produces a different cloud at
the same order. The two-step class-optimal lift is therefore
cloud-deterministic. Every optimal two-level choice lands on the same
cloud, and only the timing of the transport differs. Since the
two-step composition is a monotone transport, its W1 is the endpoint
mean difference `97 - 41 = 56`. The moved mass and C1 sums are
additional invariants of the factorization.

The base group gives the contrast. The same enumeration over its 2186
cocycles took 109 seconds and produced three profiles: `(0,2)` with
1296 codes, `(8,2)` with 864 and `(32,2)` with 26. At the base the
first-level minimum `S0 = 0` also has the minimum second level `S1 = 2`,
so the greedy profile is the two-level optimum. Each profile has a
unique first cloud and a unique final cloud, and the profiles have
different endpoints and budgets. The Q2 conservation is a tie
phenomenon: two different first-level strata reach the same two-level
class cost and then share the endpoint. At the base there is no tie,
so there is nothing to conserve.

A path is parametrized by its split counts `a_s = 1+|S_s|`, with
`k_s = k_0 + (p-1) sum a_t`. The target bound `a_s <= A k_s^theta` with
`theta < 1` is exactly subexponential class growth. Pooled over the 76
lifts of all full towers, the empirical envelope is `A = 25.8` at
`theta = 0.6`, `4.64` at `0.8`, `2.15` at `0.9` and `1.0` at `1.0`. The
per-path log-log slopes are `0.90` to `1.36`, so every computed path is
in the linear transport regime. The best path has mean `a/k = 0.245`.
Its final running density is `0.406`, and the asymptotic growth slope
fitted from the base is `0.30`. No computed path has `theta < 1`.

The r-step growth along the same path is in `rstep_growth.py`. For a
window of `r` levels the minimum density over all windows increases
from `0.012` at `r = 1` to `0.29` at `r = 11`, and the minimum growth
factor from `1.013` to `34`. The mean density is stable at `0.31` for
every window length. A single level can be almost flat, but no long
window is. The first two-level block ratio is `1.242`, exactly the
minimum two-level growth ratio in the order-81 landscape, so the greedy
tower realizes the global two-level optimum at the base.

Two transport selection policies were added to the fast tower. Mode 4
minimizes the variance load `K_1` among the class-minimal lifts, mode 5
minimizes the moved mass, both with the Fisher overlap as the secondary
tie-break. Both were run on the Gupta-Sidki base. The load policy
reproduces the Gupta-Sidki Fisher path exactly through `s = 17`, with
`k = 1449, 2187, 3249, 4707`. The moved-mass policy matches through
`s = 15` and then diverges, choosing `k = 4545` at `s = 16` and
`k = 6003` at `s = 17`, against `3249` and `4707`. The variance load is
a good proxy for the Fisher overlap on this base. The moved mass alone
is not. The base-12 Fisher tower remains the best long-run path, with
`k = 1395` at `3^17` against `4707` for the Gupta-Sidki path.

The kernel lift is computed. The square-root map `Phi(P) = sqrt(P)`
makes Fisher-Rao the chordal distance on a Hilbert sphere, with the
Bhattacharyya coefficient as inner product. The lift is a permutation
in this feature space exactly when it is collision free, and collisions
are the only nonlinearity. The transport functionals are linear in `P`,
that is in the degree-two Veronese feature.

At the order-729 critical group, the 2186 cocycles collapse to four
child clouds. All 486 `S0 = 0` codes give one cloud. The 1458 `S0 = 8`
codes give two clouds, 972 of one kind and 486 of the other, both with
next-level minimum 18 and both on the same two-level conservation
level set. The 242 `S0 = 40` codes give one cloud. The four states have
pairwise Fisher-Rao distances `0.570, 0.896, 1.347, 1.998, 2.531,
2.935`, and the centered Hellinger Gram matrix has rank 3, so they
span a tetrahedron. The split count is an affine linear functional of
the cloud, with linear reconstruction `R^2 = 1.000000`. Kernel ridge
regression of the next-level minimum from the cloud gives `R^2 = 1.0`
with the Hellinger kernel and `0.948` with the linear transport kernel.
The exact fit is interpolation on four states, not a general law, but
it shows that the information kernel linearizes the next cohomological
minimum while the measure kernel does not. At this group the lookahead
is redundant: the next minimum is constant on each cloud state.

The cloud states are non-isomorphic groups. At the critical group the
four clouds have center orders `27, 3, 3, 9`, derived subgroup orders
`27, 81, 81, 81`, and abelian invariants `[3,3,9]` and `[3,3,3]`. The
two `S0 = 8` realizations differ in the center. The conservation
relates non-isomorphic extensions, not different descriptions of one
group.

The number of distinct cloud states among the minimum-split ties was
counted along four paths. Base 12 has `1` at every level from `s = 4`
to `s = 11` and at `s = 13`, and `2` at `s = 12` and `s = 14`.
Gupta-Sidki has `1` everywhere except `s = 12`. Base 9 has `1`
everywhere except `s = 8`. Base 297 has `1` everywhere except `s = 7`,
up to `s = 12`. The cloud state space along the optimal path is a
binary-branching line, not a growing set. The tower admits a
finite-state description on clouds, with the moments and the split
count as linear coordinates. That is the clean setting for a
self-similar action on the clouds. The four-state computation at the
critical group is the first transition table of this cloud automaton.

The first two transition tables are computed by `cloud_automaton.py`.
At Q2 the parent cloud `27:648, 81:72, 729:9` has four child states
with fibres `242, 486, 486, 972`. The three class-optimal states share
the final cloud. The fourth state, with two-level sum `42`, has a
different endpoint. At the base the parent `27:72, 81:9` has three
child states with fibres `26, 864, 1296`, two-level sums `34, 10, 2`,
and three distinct endpoints. The fibres are the sets on which the
self-similar action must act. The stabiliser of a state in
`Aut(Q) x GL(D,p)` permutes the fibre, and the next computation is the
orbit decomposition of the fibres under `Aut(Q)`.

The order-81 landscape test is complete. `tie_scan.g` enumerated the
two-level trade-off for all 14 groups of order 81 with `D <= 7`, 3724
cocycles in 227 seconds. Exactly two groups have a two-level minimum
tie. Group 4 has profiles `(0,34)` with 18 codes and `(32,2)` with 8
codes, minimum `34`. Group 10 has `(8,10)` with 6 codes and `(16,2)`
with 2 codes, minimum `18`. In both, the tied profiles share the final
cloud and both geometric budget sums. The final clouds are the base
group's `S0=32` and `S0=8` endpoints, so cloud states recur across
different groups. The other 12 groups have a unique minimum. At
several no-tie groups the budgets vary within the profile, so the
budget constancy is not automatic. The shared-endpoint law holds at
every minimum tie in the landscape.

The scan also gives a local diagnostic. The two-level growth ratio
`k(F)/k` ranges from `1.242` at `SmallGroup(81,12)` to `9.000` at the
elementary abelian group. The order-243 landscape has groups with
slightly smaller ratios, `1.229` at `SmallGroup(243,3)` and
`SmallGroup(243,4)`. The local ratio is not a sufficient base-selection
criterion. A tower from `SmallGroup(243,3)` reaches `k = 2331` at order
`3^15` against `1227` for the base-12 tower, and `k = 3987` at `3^17`
against `1395`. The run was stopped after `s = 17` once the comparison
was conclusive.

The correct local comparison is the absolute class number at a common
target order. The order-81 landscape targets order 729, where the
minimum is `k(F) = 41`. That minimum is achieved by `SmallGroup(81,12)`
and by the `k = 17` groups 7, 8 and 9, which have a much larger split
sum. The order-243 landscape targets order 2187. Among the completed
groups the minimum is `k(F) = 43`, which matches the base-12 path at
order 2187. Groups 3, 4, 56 and 58 reach 43, and groups 51, 52, 53 and
59 reach 59. No completed order-243 base improves on the base-12
absolute class number at the common order 2187, but several match it.
Group 57, with `k = 35`, is the only remaining group that could go
below 43, since its two-level final class number is `39 + 2S`. Shard 1
was still running when this was written.

Matching at one order does not determine the long run. The Gupta-Sidki
base is one of the `k = 17` groups, so it also reaches 41 at order 729,
yet its long-run density is `0.456` against `0.406` for base-12. The
`SmallGroup(243,3)` tower matches base-12 through order 2187, both at
`k = 43`, is better at orders 6561 and 19683 with `81` and `99` against
`97` and `291`, and is worse from order 531441 onward with `801`
against `657`. It ends at `3987` against `1395` at order `3^17`. Local
two-level data is necessary but not sufficient.

The full order-243 scan covers 59 groups and 21,904 cocycles, in three
balanced shards with wall times 725, 692 and 1118 seconds. Five groups
have a two-level minimum tie: 2, 11, 16, 40 and 60. The strong endpoint
law, one endpoint for the whole tied set, holds at only group 11. The
weak common-endpoint law holds at groups 2, 11 and 16, and fails at
groups 40 and 60, whose tied profiles have different endpoints and
different budget sums. Endpoint uniqueness within a state already fails
at group 2, where 8 of the 72 codes of the `(26,8)` profile have two
distinct endpoints, as `endpoint_probe.g` verifies over all 242 codes.
The class-budget identity holds at all five ties. The order-243 minimum
at order 2187 is `k(F) = 43`, achieved by groups 3, 4, 56, 57 and 58,
matching the base-12 value 43. No order-243 base improves on it. Group
21 has the smallest local ratio, 1.081, but its absolute endpoint is
107, so the ratio is not a useful ranking.

The next layer is order 729. The class numbers of its 504 groups are
quantized, with values `41, 57, 73, 89, 105` and larger, and 41 groups
have the minimum `k = 41`. The cheap sectors `D = 3` and `D = 4` were
scanned completely. The `D = 4` sector gives the breakthrough.
`SmallGroup(729,35)` has two-level minimum `2`, profile `(0,2)` on 36
codes, and endpoint `k(F) = 49` at order 6561, against `97` for the
base-12 path. Group 44 reproduces the Q2 conservation with tied
profiles `(0,26)` and `(8,18)` and a shared endpoint at 97.

The tower from `SmallGroup(729,35)` runs `41, 43, 49, 67, 185, 267,
369, 1107` at orders `3^6` to `3^13`. The base-12 path at the same
orders is `41, 43, 97, 291, 313, 603, 657, 963`. The new path is ahead
through order `3^12`, by factors up to `4.3`, and is overtaken at
`3^13` when it pays a full split, `369` to `1107` against `657` to
`963`. It continues `2313` at `3^14` and `4347` at `3^15`, against
`1209` and `1227`. The run was stopped after `s = 15` once the
comparison was conclusive. The two-level winner at `3^8` loses by
`3^15`. The per-order minimum must be optimized over longer blocks,
`r = 3` or `4`, not just two levels.

The `r = 3` test is done. From the tower's second state, of order 2187
with `k = 43` and `D = 4`, all 80 second-level choices were scanned and
each child's true third-level minimum was computed. The minimum of
`S1+S2` is `10`, achieved by 18 choices, equal to the tower's `2+8`.
The alternatives with a smaller third split pay a much larger second
split, `(34,0)` against `(2,8)`. The `r = 3` final class number is `67`,
the tower value. The greedy path is `r = 3` optimal from this state.

The `D = 5` sector is complete: 12 groups, 2904 cocycles, 455 seconds.
The best endpoint is 49, at groups 34 and 35, both with profile
`(0,2)`. Group 37 has the shared-endpoint tie `(0,18)` against
`(8,10)` at endpoint 81. All other groups give 129 or 145. No group
reaches 45 or 47. The two-level floor at `3^8` over the `k = 41` sector
with `D <= 5` is therefore 49. The `D = 6` and `D = 7` sectors remain,
but the floor of the two-level sum appears to be 2, which gives 49 for
`k = 41` and at least 61 for the next class number 57.

The second 49-endpoint base, group 34, follows a better path than 35:
`99, 153, 171, 273, 819, 1737` at orders `3^9` to `3^14`, against
`291, 313, 603, 657, 963, 1209` for base-12. It beats base-12 at
`3^13`, `819` against `963`. At `3^14` it is at `1737`, already above
base-12's final value `1395` at `3^17`. Since the class number is
nondecreasing, it cannot win the long-run comparison. The 35 path is at
`2313` by `3^14`. This is a pruning rule: a candidate is dead as soon
as its class number exceeds the base's class number at the target
order.

The tie-breaking policy inside the minimum-split fibre decides the
outcome. From the same base and the same two-level endpoint 49, modes 2
(Fisher overlap) and 4 (minimum variance load) follow `369, 1107,
2313` at orders `3^12` to `3^14`. Modes 1 (first code) and 5 (minimum
moved mass) follow `321, 387, 585, 747, 801` at orders `3^12` to
`3^16`. The first-code policy avoids the full split at `3^13`. At
`3^16` it is at `801`, against `1377` for base-12, and its growth slope
from the base is about `0.27`, below the base-12 value `0.30`. The
cloud overlap does not distinguish the policies, because the fibre has
a single cloud at those levels. This is the first path ahead of
base-12 at a late level. At `3^17` it pays a full split, `801` to
`2403`, all classes splitting, and ends at `2403` against `1395`. It
loses at the target order. The sawtooth catches the path at the last
level.

#### The fibre-choice rule and full splits

A full split is a lift with `k(E) = p k(Q)`, equivalently
`S = k(Q)-1`. The sharp question is whether every fibre-choice rule
hits one within a bounded number of levels. The offset experiment on
`SmallGroup(729,35)` chooses the code at position `off mod n` in the
minimum-split fibre, then applies the rank guard.

- Offset 0 and mode 1: full split at `s = 16`, `801` to `2403`.
- Offset 1: full split at `s = 10`, `89` to `267`.
- Offset 2: full split at `s = 16`, `657` to `1971`.
- Offsets 3 and 5: no full split to `s = 15`, but pruned because `1611`
  at `s = 15` exceeds the target 1395.
- Fisher and mode 4: full split at `s = 12`, `369` to `1107`, pruned at
  `s = 14`.
- Base-12 Fisher: full split at `s = 8`, `97` to `291`, and recovers to
  the best final value 1395.

Every policy that survived to `s = 16` hit a full split at the `s = 16`
lift. The delay ranges from `s = 8` to `s = 16`, but no sampled rule
avoided a full split through the target. The winning base-12 path had
the earliest full split and recovered. A full split is not fatal by
itself. The post-split recovery decides the outcome, so the negative
proof must bound the recovery, not merely count full splits.

The full sample of 16 offsets confirms this. No policy beats `1395`.
The best is offset 14321 at `1587`, without a full split. The
first-full-split levels are 9 for six policies, 10 for one, 13 for one
and 16 for three. Five policies avoid a full split to `s=16`, and all
five still lose, ending between `1587` and `4563`. The strongest
challenge, offset 458807, is at `1017` at `3^14` and `1179` at `3^15`,
ahead of base-12 at both levels, then jumps to `4563` at `3^17`.
Avoiding the full split is neither necessary nor sufficient. The
recovery and the sizes of the non-full splits decide the result.

#### Function-space geometry and flows

Two intrinsic embeddings turn the clouds into Hilbert-space vectors
without arbitrary Euclidean coordinates. The Hellinger embedding
`u = sqrt(P)` in `L^2` gives `||u_P-u_Q||^2 = 2(1-BC)`. The quantile
embedding in `L^2([0,1])` gives `||q_P-q_Q||^2 = W2(P,Q)^2`, the
McCann isometry. The quantile space is infinite-dimensional, and the
straight line `(1-t)q_P + t q_Q` is the displacement interpolation,
the W2 geodesic.

`hilbert_flow.py` implements both. The quantile W2 matches the
discrete W2 to `3e-3`. The displacement flow from the first to the
last cloud has exact distances `t d` and `(1-t) d`. The combined
kernel `BC + exp(-W2^2/(2 sigma^2))` has rank 16 on the tower, and a
kernel ridge regression of the class number gives leave-one-out
`R^2 = 0.88`. `cloud_geometry.py` adds the metric zoo and statistics,
with kernel PCA spectrum `0.63, 0.19, 0.10, 0.04` and a softmax
gradient flow whose loss falls from `0.0189` to `0.0039`.

`lie_geometry.py` tests the Lie-theoretic approximations. The
Gaussian half-plane is only a coarse model and was dropped as a metric
choice. The intrinsic Fisher-Rao comparison angles spike at the
sawtooth transitions: `2.59` at `s=8`, `2.53` at `s=10`, `3.00` at
`s=12`, `2.92` at `s=13`. The W2 angles and the Grassmannian principal
angles saturate near `pi/2` and do not discriminate. The raw KL is
corrupted by disjoint supports, reaching `8.7` where the JSD is
`0.24`. The intrinsic FR angles and the quantile-space flow fit the
data. The other two constructions do not.

`policy_gradient.py` optimizes the policy weights on the dumped
candidate features `(S1, 1-BC, mass, C1, D, 1)`. The learned weights
are `S1 = -5.22`, `D = +2.45`, `C1 = +0.19`, `1-BC = +0.02` and
`mass = -0.04`. The induced policy agrees with min-S1 at all 8 levels,
and its surrogate loss `-0.5108` is essentially the min-S1 value
`-0.5102`, against `0.0547` for min-BC. The cohomological feature
dominates and the geometric features are secondary. The continuous
optimization validates the lookahead rather than replacing it.

`cloud_localize.py` tests the localization. With the 16 tower clouds
and the four critical-group child states, the combined intrinsic
kernel has participation dimension `1.94`, with spectrum `0.688, 0.186,
0.071`. A regression of `log k` on the first chart coordinate gives
`R^2 = 0.939`, on two `0.966`, on three `0.979`, on four `0.990`. The
chart traces the tower from `+1.01` to `-0.87` and places the four
critical states at `+0.29` to `+0.96`, at the low-k end. The class
number therefore lives on a two-dimensional chart of the cloud
manifold, and the softmax family on the chart is the differentiable
shrink toward a target region. The chart does not distinguish
candidates inside a fibre, because they share a cloud. It is a
state-space reduction, not a solution of the fibre-choice problem.

Files: `cloud_geometry.py`, `hilbert_flow.py`, `lie_geometry.py`,
`policy_gradient.py`, `policy_sample.py`, `fullsplit_scan.py`,
`feature_dump.g`, `cloud_geometry_stats.csv`.

A reproduction guide, with commands for the scanner, the validations,
the landscape, every tower and every probe, is in
`results/searches/cloud_selection/README.md` under "Reproduction".

Files: `results/searches/cloud_selection/base_scan.g`,
`scan_splitting.c`, `cloud_tower_capacity.g`, `cloud_tower_floor.g`,
`cloud_tower_lookahead.g`, `cloud_tower_beam.g`,
`zero_probe.g`, `zero_probe6.g`, `full_tradeoff_Q2.g`,
`cloud_transport.py`, `cloud_stats.py`, `cloud_stats_norm.py`,
`transport_envelope.py`, `tower_base12_fisher_transport.csv`,
`cloud_tower_transport.g`, `cloud_tower_transport_mass.g`,
`candidate_clouds.g`, `candidate_clouds_base.g`, `kernel_geometry.py`,
`invariant_probe.g`, `cloud_tower_states.g`, `cloud_tower_states12.g`,
`cloud_tower_states9.g`, `cloud_tower_states297.g`,
`tie_scan.g`, `tie_analysis.py`, `cloud_automaton.py`.

#### Design obstructions

Two structural facts constrain any construction.

1. Class two kernel obstruction. If `N` is central of order `p^d` and
   the quotient is `Q`, the translations on a fibre lie in the image of
   the commutator map from the centralizer, so every fibre has at least
   `|N| / |Q|` orbits. A class two design with `|N|` much larger than
   `|Q|` has exponentially many orbits on the generic fibre.

2. Unipotent orbit counts. A cyclic unipotent group acting on
   `F_p[x]/x^m` has unit orbits modulo the cyclic subgroup, which are
   exponentially many. The full unitriangular group has only `m(p-1)+1`
   orbits by the first nonzero coordinate. The good action needs a
   large unipotent group, which costs generators.

The set of designs tested, permutation modules, class two extensions,
Nottingham unipotent modules with a degenerate cocycle, maximal class
towers, and affine unitriangular towers, all have exponential class
growth. The next candidate class would need a finitely generated tower
whose level quotient has a large unipotent action and a cocycle that
makes almost every nontrivial fibre transitive. No such construction is
known at present.

## Checkpoint: automaton space, C core, relative action, template search

Date: 2026-12-09.

### Automaton family and C core

Every d-state Mealy automaton over q letters is now an executable
self-similar group.  `automata.py` builds the tables, the level
permutations, the canonical state relabeling, the GAP path and the
accelerated scan.  `automata_core.c` with the ctypes wrapper
`automata_c.py` computes the level permutations, closes the group with
a hash set, counts conjugacy classes with an early abort at the class
cap, runs the automata with OpenMP, and stops the closure at an order
cap.  A generator/section split was added: only the first `ngens`
states generate the group and the remaining states are sections, so a
large structured machine can have a small effective rank.

Validation, exact:
- The package Grigorchuk spectrum at all six levels: orders 2, 8, 128,
  4096, 2^22, 2^42 and class numbers 2, 5, 20, 61, 619, 61216.
- The odometer gives k_n = q^n for q = 2 and q = 3.
- The binary two-state family matches the GAP scan on all 252 values.

Measured speed:
- Binary two-state family, levels 1 to 7: 0.1 s against 7.2 s GAP.
- Binary three-state level 4: 0.58 s against 29.1 s.
- Hybrid binary three-state levels 1 to 5: 179 s against 583 s of
  accumulated GAP level time, with identical survivors 996, 996, 996,
  996, 964.
- Order cap: at binary level 5, cap 100000 gives 1.67 s and cap
  1000000 gives 37.5 s, with the same 756 exact and 240 fallback.
  At ternary level 3, cap 100000 gives 2.43 s and cap 1000000 gives
  22.95 s, with 294 and 288 fallback.
- Structured large machines: 1000 states evaluate in 6 ms and 10000
  states in 28 ms.  The general binary 1000-state family has about
  10^6300 members, so blind table search at that size is impossible.

The fast scan writes rows incrementally.  Every chunk of C results and
every completed GAP shard appends and flushes its rows, and progress
is printed, so the CSV is readable while the scan runs.

### Relative action and gauge

The tower path is the reference.  The relative action is
t_n = log(k_n / k_n^ref), with rho the fitted slope.  The tower has
rho = 0; negative rho means beating the tower profile.

- Holdout forecast: fit levels 1 to 9 and predict 10 to 12.  The
  exponential law overpredicts by up to 124 percent at level 12.  The
  subexponential and intermediate laws forecast within 4 to 24 percent,
  and the intermediate law is best at the three-step horizon with 3.8
  percent error.
- The four-state atom from the relaxed search has
  k = [2, 4, 8, 10, 16, 64, 848] at levels 1 to 7 and rho = +0.402.
  Its five-level advantage was a transient.
- The finite-group trap appeared immediately: a template point with
  order 16 has bounded classes and a negative raw slope.  The growth
  certificate now requires strict order growth across the last three
  observed levels.
- Gauge: state relabeling and alphabet conjugation leave every level
  class number exactly unchanged, verified at levels 1 to 3 on the
  binary two-state atom.  These are flat directions.  Descent is
  transverse.

### Template cross-entropy and its validation failure

`large_search.py` implements a bitwise cellular template with d = 2^m
states, k generators, sections

    s_j' = s_j XOR (a[x][j] AND s_{j+1}) XOR b[x][j],

and output swap iff the parity of (s AND omask) is one.  The parameters
are 5m bits, so every point is an actual d-state self-similar group.
The cross-entropy method keeps Bernoulli distributions with an elitist
archive and a blended update.

- d = 64 pilot, 16 samples and 8 generations: rho improved from
  +0.101 to -0.1525, with k = [2, 5, 5, 10, 11, 13, 13, 26, 28, 32].
  Extended, the orders grow to 2048 and the classes to 56 at level 15,
  with relative rho -0.158.  The order plateaus at levels 14 and 15, so
  the three-level certificate fails, and level 16 exceeds the uint16
  degree limit.
- Validation on the m = 2 template, d = 4 and 1024 parameter points.
  Exhaustive enumeration gives 534 growing points; the best has
  rho = -0.0914 with k = [1, 2, 4, 5, 10, 11, 11, 13, 26, 28].  The
  cross-entropy with 16 samples and 12 generations found only
  rho = +0.0145 with the binary two-state sequence.

The cross-entropy does not find the exhaustive ground truth at m = 2.
The d = 64 candidate is therefore not validated and must be treated as
a lucky sample until the search passes the small-template check.  The
validation protocol is now part of the workflow: any new search is
first checked against an exhaustively enumerable template.

After the checkpoint an entropy floor was added: every Bernoulli
probability is clamped to [0.1, 0.9] after the elite update and after
seeding, so the distribution cannot collapse.  With 32 samples and 15
generations the search then finds the m = 2 exhaustive best
rho = -0.0914 in both tested seeds.  With 16 samples and 12
generations it still misses it at +0.0145.  The fix is validated at the
larger budget, and the small budget is insufficient.

The 1024-state search (m = 10, d = 1024) used 32 samples, 15
generations, and levels 1 to 10.  The best point has rho = -0.1217 with
k = [1, 2, 4, 4, 4, 4, 8, 8, 16, 32]; the classes equal the orders, so
the level groups are abelian.  Extended to level 15, the sequence is
k = [1, 2, 4, 4, 4, 4, 8, 8, 16, 32, 64, 64, 128, 256, 256], the
relative rho becomes +0.0236, and the last three orders 128, 256, 256
fail the growth certificate.  The ten-level advantage was a transient.
The large-state search is fast, minutes, but the template's best
points found so far are finite-window transients, like the d = 64
candidate.

The class-economical candidate.  The centralizer and economy filter
produced a 1024-state template point whose class sequence is
k = [1, 2, 5, 10, 19, 23, 50, 52, 88, 92, 100, 104, 224, 256, 320,
352, 784, 1040] at levels 1 to 18, with orders up to 8388608.  The
groups are abelian only through level 2.  The central count at the
tail is 4, the maximum class size is 4096 at level 14, and the
class-to-order ratio falls to 0.000124 at level 18, four times below
the tower's 0.0005.  The full-window relative slope went from +0.028
at 13 levels to +0.012 at 15 and +0.004 at 18, with irregular class
increments (0.095, 0.801, 0.283 at levels 15 to 18).  The mixed model
is the best fit by AIC and BIC, with the subexponential model second.
GAP's ActivityPerm reproduced levels 5 and 14 exactly and computed 15
to 18, with level 18 in 57 s.  The candidate is more economical than
the tower and sits below the extrapolated tower path in absolute class
number, but its growth rate is still about 0.36 and the relative slope
has only approached zero, so it is not yet an asymptotic improvement.
Levels 19 and 20 are running.

The m = 3 ground-truth failure.  The exhaustive best is rho = -0.1609
with k = [2, 5, 5, 5, 11, 13, 13, 13, 28, 32].  The cross-entropy with
32 samples and 15 generations found -0.0914 with the m = 2 sequence.
The cause is coverage and exploration: 480 evaluations are 47 percent
of the 1024 m = 2 points but 1.5 percent of the 32768 m = 3 points,
and the entropy floor gives a distant 15-bit point a probability of
about 4e-6 per draw.  The search is a local stochastic optimizer, not
a global one.  This is a caution for all sampled large-state results.
The ground truths are stored compressed: `ground_truth_m2.json.gz`
(992 bytes from 52.5 KB) and `ground_truth_m3.json.gz` (980 bytes from
55.5 KB).  The m=3 ground truth has 4946 passing points and best key
-0.12424, with the sequence [2, 5, 5, 10, 11, 13, 13, 26, 28, 32] that
plateaus at level 15.  `ground_truth.py` writes gzip and
`load_ground_truth` reads either the compressed or the plain form.

Quick ten-level rungs.  The search was reframed to the ten-level
objective, where the m=3 seed is valid, with 24 samples, 10
generations, a screen at level 5 keeping 35 percent, and a small
uniform mixture.  A duplicate evaluation inside the search, which ran
every generation twice, was removed.  The m=4 and m=5 rungs reproduced
the seed key -0.1242 and found nothing better.  The m=6 rung found
k = [2, 5, 11, 13, 28, 29, 31] with key -0.1365; extended, the class
number jumped from 31 to 308 at level 8 and the relative slope became
+0.102, so it is another transient.  The quick rung costs minutes.

Larger rungs.  m = 7 and m = 8 reproduced the seed key -0.1242 and
found nothing better.  m = 10, seeded from the economical 1024-state
candidate, returned exactly that candidate as its best point, all 40
table coordinates identical to the seed, with key -0.0473 at ten
levels and no generated variant below it across ten generations.  The
candidate is therefore a local optimum of the ten-level objective in
the 1024-state family.  That objective favors the m = 3 profile, so
the large-m comparison has to be made on the long horizon, which is
what the level-20 split computation provides.

The rungs above m = 10 cannot use that candidate as a warm start.
The template sends bit j to bit j+1 mod m, so adding a bit changes the
cycle and zero filling breaks the old machine.  The embedded candidate
failed the ten-level certificate at m = 11 and the m = 12 and m = 13
seeds likewise failed, so those runs were broad probes rather than
lifts.  The m = 11 run, 2048 states, took 23 s and reached -0.1365 on
the known transient [2, 5, 11, 13, 28, 29, 31].  The m = 12 run, 4096
states, took 33 s and reached +0.0571 on [2, 5, 11, 13, 28, 32, 40,
56, 128, 160].  The m = 13 run, 8192 states, took 56 s and reached
-0.0521 on [2, 5, 10, 14, 23, 25, 29, 31, 76, 80], which jumps from 31
to 76 at level 9 and hits the order cap at level 12.  None beats the
m = 3 seed at ten levels.  The engine handles thousands of states in
seconds, but a fresh 55 to 65 bit space with 240 samples is a blind
probe, so these runs cannot settle the large-state question.

Level-20 centrality.  The level-20 extension of the economical
candidate has kernel of order 2, the non-identity kernel element moves
all 1048576 points and is central on the generators, so the extension
is a central C_2 extension and k_20 = 1552 + 1 + |S|.

The split test was corrected and validated.  The two lifts qhat and
qhat z are conjugate exactly when some c in the centralizer of q has
Comm(qhat, chat) = z, so a class SPLITS exactly when no such witness
exists.  The pilot's earlier labels marked the witness, the opposite
of the split flag.  The test was validated at levels 10 to 11, where
k10 = 92 and k11 = 100 are known exactly: the kernel has order 2 and
is central, 84 non-identity classes have a witness, 7 do not, and
92 + 1 + 7 = 100.  The counter is `gap_split_sweep.py`.

The pilot with GAP's default workspace then completed on the real
lift: the level-19 group has 1552 classes in 87.5 s, and the first
five classes took 38.3 s.  With the corrected reading, classes 2 to 5
have witnesses and class 6 splits.  The direct level-20 class
computation remains out of reach: 33554432 elements of degree
1048576.

The four-shard full count failed on memory.  Run concurrently, the
four GAP processes reached 5 to 12 GB each, the machine hit zero
available memory, and two shards were killed during the level-19
class computation.  The two survivors had processed 30 classes when
they were stopped.  The full count needs one or two processes at a
time, and the shard design should be revisited before rerunning.

Long-window certificate.  `long_window_certificate` in
`automaton_action.py` checks order growth across a window of six or
more levels rather than four consecutive ones, and reports the strict,
flat and decreasing steps, the final plateau length, and the relative
slope on the same window.  It is threaded through `evaluate_params`,
`_score_all` and `search` as `cert_window` and `budget`, with
`LARGE_SEARCH_BUDGET` and `LARGE_SEARCH_CERT_WINDOW` in the command
line.

The test on the m=3 champion shows why the window matters.  At twelve
levels the four-level test rejects it, because levels 9 to 12 are 256,
512, 512, 512.  The six-level window over 7 to 12 sees growth from 64
to 512 and accepts it.  The champion at level 16 has order 4096, at 18
order 16384 with 160 classes, at 21 order 32768 with 224 classes, and
at 22, 23 and 24 order 65536 with 352 classes, and at 25 order 131072
with 608 classes.  The level-23 and level-24 kernels are trivial,
since the order did not grow, so k23 = k22 and k24 = k23.  It is an
infinite group that grows in steps, with plateaus of two or three
levels.  Calling it a finite trap was wrong.

The fast profile computes the order first and counts classes only at
growth levels, in a pc-group image rather than in the degree-2^n
permutation group.  The size times at levels 21 to 25 were 25.0, 48.0,
84.1, 178.2 and 360.1 s, and the pc class count took 5.7 s at level
21, 7.1 s at level 22 and 57.0 s at level 25, against 73.7 s for the
direct class computation at level 21.  The class rate over levels 16
to 25 is log(608/112)/9, about 0.188 per level, against the tower
reference rate 0.316.  The long-window relative slope is -0.150 over
22 to 25, -0.085 over 20 to 25, and -0.123 over 18 to 25.  All three
windows remain negative.

Champion structure.  `champion_structure.py` writes the record
`champion_m3.json` with the parameter point, the full state table, the
affine description and the exact level data.  The transitions are
affine over F_2^3, p_x(s) = t_x XOR L_x s, with
L_0 = [[1,1,0],[0,1,0],[0,0,1]], t_0 = 5 and
L_1 = [[1,1,0],[0,1,1],[0,0,1]], t_1 = 4.  The two maps generate a
group of order 8, the linear parts generate a Sylow 2-subgroup of
GL(3,2) of order 8, and the output is the linear form s_0 XOR s_1.

`gap_champion_invariants.py` gives the level-group structure.  At
levels 8 to 24 every group is metabelian, and G/G' is C_2 x C_8 at
levels 8 to 14 and C_2 x C_16 from level 16 to 24, so the
abelianization has rank two and is constant at order 32 for the last
nine levels.  The derived subgroup orders are 8, 32, 32, 128, 128,
512, 512, 2048, 2048 at levels 8, 10, 12, 14, 16, 18, 20, 22 and 24.
The derived exponent therefore gains 2 every four levels, a steady
factor of the square root of 2 per level.  The center has order 2 or
4 and the nilpotency class rises from 4 to 8.  The class count per
coset of the derived subgroup, k/|G:G'|, rises from about 1.6 to
about 11 over levels 8 to 24, while |G'| grows by a factor of 256.
The class/derived exponent alpha = log k / log |G'| falls from 0.97
at level 16 to 0.77 and stays at 0.77 through level 25.

Level 26 could not be computed.  GAP reached its workspace limit in
StabChainRandomPermGroup at degree 67108864, after 22.5 GB resident,
so the level-26 point remains open.

Module orbits.  `gap_champion_module.py` computes the conjugation
action of G_n on its derived subgroup.  The derived subgroup is
abelian, so the action factors through G/G'.  At levels 18 and 20,
with |A| = 512 and |Q| = 32, there are 52 orbits, of sizes 1 (two
orbits), 2 (one), 4 (three), 8 (thirty) and 16 (sixteen), and the
fixed subgroup has order 2.  At levels 22 and 24, with |A| = 2048,
there are 148 orbits, with the same small sizes and 112 orbits of size
16.  The orbit sizes are bounded by 16, but the orbit count grows from
52 to 148 as |A| grows by 4, so it grows like |A|^0.75.  The class
number grows like |A|^0.6 to 0.8 across the windows, exponential at
about 0.19 to 0.27 per level.  The bounded orbit size is the only hint
of compression, and it is not enough to bend the class count.

Evolutionary path, first rung.  The m=3 champion was lifted exactly
into m=4, since its top coefficients are zero, and used as the seed of
a long-window search: nmax 15, certificate window 6 over levels 10 to
15, 24 samples and 10 generations.  The seed key was -0.1742.  The
search found -0.2255 with
k = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40] and orders
[2, 4, 4, 8, 8, 32, 32, 64, 64, 256, 256, 512, 512, 1024, 1024].  The
four-level test rejects it because the last two orders are equal,
while the six-level window accepts it.  Extended with the fast method
the order resumed: 2048 at level 16, 8192 at 18 and 16384 at 20, with
classes 56, 128 and 160.  At level 20 the winner and the champion have
the same order, 16384, and the same class number, 160.  Over the
aligned levels 10 to 20 the winner's relative rate is -0.1294 against
the champion's -0.1119, so it is better on that window, but the
catch-up makes the next levels decisive.  The winner has a[1][3] = 1,
so it does not lift exactly into m=5.

Second rung and the validation gate.  The m=5 search from the same
exact lift improved the key to -0.2640 with
k = [2, 2, 2, 2, 5, 5, 5, 5, 11, 11, 11, 11, 13, 13, 13] and orders
[2, 2, 2, 2, 8, 8, 8, 8, 32, 32, 32, 32, 64, 64, 64].  Extended, the
order jumps to 256 at level 17 and then remains 256 through level 20,
with 28 classes.  The four-level test rejects it and the six-level
window, which includes the jump at 17, accepts it, so the certificate
alone is not enough.  The gate also requires a tail plateau of at most
two levels.  `validate_proposals.py` automates it: it takes the top
proposals recorded by the search, extends each with the fast GAP
method to the validation depth, and accepts a proposal only if its
aligned relative rate beats the seed, the certificate passes, and the
tail plateau is at most two levels.  The search now records the top
archive points in the output JSON.  The m=4 winner passes the gate at
level 20 with tail plateau zero and is under extension to level 25.

Extension to level 24 gave orders 16384, 32768, 32768 and 65536 with
classes 160, 224, 224 and 352 at levels 21 to 24, so at level 24 the
winner matches the champion again.  The level-25 step was stopped and
relaunched with the GAP flags -o 26g -K 28g.  The generators
`gap_fast_profile.py` and `gap_champion_fast.py`, and the validation
gate `validate_proposals.py`, now use those flags by default, with
`GAP_WORKSPACE_FLAGS` as the override.

Level 25 gave order 65536 and 352 classes, so the winner stays below
the champion's 131072 and 608.  Pointwise, the winner has at most as
many classes as the champion at every level from 16 to 25, with strict
inequality at eight of the ten levels.  The aligned rates are -0.1243
against -0.1129 over levels 10 to 25, with the winner better, -0.1090
against -0.1390 over 16 to 25, with the champion better, and -0.1342
against -0.0850 over 20 to 25, with the winner better.  Under the
longest-window rule the winner passes, so it is the first evolutionary
champion, with the caveat that its catch-up could resume and its order
is in a plateau at levels 24 and 25.  Its a[1][3] = 1 means it does not
lift exactly into m=5.

Constrained rerun.  Holding a[x][3] = 0 and seeding from the projected
winner, the search returned that same point with key -0.2255 and could
not improve on it.  The gate validated the top proposals to level 20.
The sequence is exactly the unconstrained winner's
[2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40, 56, 56, 128,
128, 160], the aligned rate is -0.1294 and the tail plateau is zero.
The projected winner is therefore exactly embeddable and keeps the
validated profile of the first evolutionary champion through level 20.
The a[1][3] bit was not needed for the profile over the validated
range.

m=5 rung.  The exact lift of the projected winner seeded the m=5
constrained search, with a[x][4] = 0.  The search again reached the
flat candidate at -0.2640, with orders flat at 256 and 28 classes from
levels 17 to 20, and the gate rejected it with tail plateau 3.  The
seed itself came back at -0.2255 with its exact profile, and a third
proposal at -0.2191 had rate -0.1184, worse than the seed's -0.1294.
No embeddable improvement appeared, so the first evolutionary champion
stands.  Its projected form matched the unconstrained twin exactly at
levels 21 to 25: orders 16384, 32768, 32768, 65536, 65536 and classes
160, 224, 224, 352, 352.  At level 25 the first evolutionary champion
has 352 classes against the original champion's 608.

The level-26 attempts failed at the pre-set memory limit inside the
random stabilizer chain, first at -o 26g -K 28g and then at the
machine's maximum, -o 28g -K 30g.  Level 25 is therefore the verified
horizon for the first evolutionary champion.  Level 27, at degree
134217728, is beyond reach on this machine.  The way past the wall is
the metabelian reduction |G_26| = 32 |G_26'| if the abelianization is
still C_2 x C_16, with the abelian derived subgroup computed by linear
algebra instead of a full stabilizer chain at degree 67108864.

m+2 rung.  The projected champion was lifted exactly into m=6 and
used as the seed of the constrained long-window search, with
a[x][5] = 0, nmax 15, certificate window 6, 24 samples and 10
generations.  The search returned the seed itself at -0.2255 in every
generation.  The gate validated the top proposals to level 20: the
seed came back at -0.1294 with tail plateau zero, a second proposal at
-0.2191 had rate -0.1184 and was worse, and a third was skipped
because the C core stopped at level 14.  No improvement appeared, so
the two-size jump does not escape the family.  This agrees with the
structural comparison below.

m=8 rung.  The projected champion was lifted exactly into m=8, with
four new columns and twenty new bits, and the top a bits held at zero.
The long-window search returned the seed itself at -0.2255 in every
generation.  The gate extended the seed to level 20 with its exact
profile, rate -0.1294 and tail plateau zero, and skipped the two other
proposals because the C core stopped at level 14.  The four-size jump
does not escape the family either.

Structural comparison.  The first evolutionary champion is affine
over F_2^4, but only eight of its sixteen states are reachable from
the generators: 0, 1, 2, 3, 12, 13, 14 and 15, the subspace where bits
2 and 3 are equal.  Its effective core is therefore three-dimensional,
like the m=3 champion, but the transition tables differ, some states
send both letters to the same target, the translations are
t0 = t1 = 14, and the output is s_0 XOR s_2.  The level groups are of
the same type: at level 12 both champions have order 512,
abelianization C_2 x C_8, derived subgroup 32, center 2 and are
metabelian.  At level 10 the m=4 champion has order 256, derived 16
and nilpotency class 5.  The growth laws are the same, shifted by one
order bit: the order exponent gains about 0.556 per level over levels
16 to 25 in both machines, and the class number scales as |G|^0.53 in
both.  The evolutionary champion's lower class numbers are an offset,
not a slower rate.  It is a close sibling in the same affine
metabelian family, not an escape from the m=3 champion's structure.
The literal level-12 IdGroup check hung in the small-groups lookup and
was stopped, so the invariants match but the isomorphism is
unconfirmed.

Tower-guided embedding.  The tower rule was applied to the embedding
step from the projected champion to m=5.  For each of the 32 settings
of the new column, the level-15 data came from the C core and the
level-16 data from GAP.  Among the 19 settings with a nontrivial
kernel of order 2, the increment k16 - k15 is exactly 16 in every
case, so the split set at the step from level 15 to 16 is invariant
under the new column and the zero-fill is already tower-optimal.  One
setting, all new bits one, has k15 = 16 and a trivial kernel at level
16, so its zero increment is a plateau and not a tower extension.
The tower method therefore does not produce a better last step for
this family.  Twelve settings were skipped because the C core stopped
before level 15.

Tower-guided full search.  A cross-entropy search at m=5 scored every
kept mutant by k16 - k15, with the C core pre-filtering level-15
blow-ups and a single GAP process evaluating levels 15 and 16.  With
the raw increment the best was 8, but that machine's level-15 group is
abelian of order 8, so the raw criterion collapses to tiny groups.
With the size constraint 512 <= |G15| <= 20000, which contains the
champion's 1024, the search found no improvement.  Most generations
had no valid in-band mutant, and the few kept all tied the seed at
increment 16 with order 1024, 40 classes at level 15 and order 2048,
56 classes at level 16.  The champion is tower-optimal within its size
class, and the last step is rigid under both the new-column sweep and
the full search.

Extension cloud at G13.  The cloud lifting was applied to the
champion's first nontrivial growth step, level 13 to 14.  The split
test found a central C_2 kernel, 32 classes in G13 and 7 splitting
classes, so k14 = 32 + 1 + 7 = 40, matching the champion.  The
abelianization C_2 x C_8 contributes two Ext factors and the Schur
multiplier C_2^4 contributes four, so dim H^2(G13, C_2) = 6 and the
cloud has 64 central extensions.  The early scanner `scan_splitting`,
fed by GAP's `TwoCocycles` and the SQ collector with p = 2, found a
minimum split set of 1, attained by 12 codes: 22, 23, 26, 27, 28, 29,
48, 49, 54, 55, 60 and 61.  The built extensions have order 1024 and
34 classes each, confirmed by direct class counts.  The champion's
extension is therefore six classes above the cloud optimum at level
14.  This is the first positive result of the cloud-lifting pipeline:
the quotient-level cloud can extend the tower more slowly than the
champion's own machine.  The next questions are the recursive cloud
tower from the better extension and whether an automaton can realise
it.

Recursive cloud tower.  Starting from G13, the greedy minimum-split
lift was iterated.  The class numbers are 32 at level 13, 34 at 14,
38 at 15, 40 at 16 and 65 at 17, with split sets 1, 3, 1 and 24.  The
m=4 champion's tower at the same levels is 32, 40, 40, 56 and 56.
The cloud tower is better at levels 14, 15 and 16, by 6, 2 and 16
classes, and worse at level 17, 65 against 56.  The split set jumps
from 1 at the step from 15 to 16 to 24 at the step from 16 to 17,
with D dropping from 6 to 5, so the greedy local choice loses its
advantage at 17.  A lookahead over the cloud choices and the
automaton realisation are the next questions.

Cloud action search.  The cloud tower's class numbers at levels 13 to
17 were used as the reference of the relative action, with the m=4
champion as the seed.  Without a size guard the m=4 search found only a
finite trap, order 32 and 11 classes at every level, with slope -0.158
against the seed's -0.0124.  A guard was added: the final order must
be at least 512, the order of the base G13, and never shrink.  The
m=5 search from the exact lift then found no machine beating the seed.
Most generations had no valid machine at all, and the few kept tied
the seed at -0.0124 with the champion's own levels [32, 40, 40, 56,
56].  The cloud tower's levels 14 to 16 are therefore not realised by
the mutations sampled around the champion, which is consistent with
the rigidity found earlier.

Cloud automaton of the extended tower.  The two-level profile scan
over the 63 cocycles of G13, with the optimal second lift computed for
each, groups the cocycles into 7 child-cloud states with fibres 3, 32,
8, 4, 4, 8 and 4.  The states with first-lift split S0 = 1 are states
6 and 7, with clouds [16:640, 32:192, 64:144, 128:40, 256:4, 512:2,
1024:2] and [16:640, 32:224, 64:112, 128:32, 256:12, 512:2, 1024:2].
The second-lift split is 3 on most branches and 15 on some, and the
transitions are nondeterministic: each state has two to four distinct
next clouds, so the child cloud does not determine the next one and
the early deterministic cloud automaton becomes a nondeterministic one
for the champion's tower.  The 7-state table is the compact base-path
mapping of the extended cloud.

Marked cloud automaton.  Marking each child cloud by its first
cocycle and adding the optimal second lift gives a functional graph
with 63 first nodes, 26 distinct next nodes and 89 nodes in total.
It has no recurrent node and no cycle.  The unmarked cloud strings do
not recur either: there are 7 distinct level-14 clouds and 14
distinct level-15 clouds, with empty intersection.  The extended
cloud therefore does not close into a finite-state cloud automaton at
these levels, unlike the Nottingham tower, whose cloud states
recurred.  The 7-state table is a compression of the level-14
choices, not a closed machine.  The realisation gap persists.

Gate test.  The two proposals were run through the gate.  The m=5
winner had relative rate -0.1990 over levels 10 to 20, a passing
certificate and a tail plateau of 3, so it was rejected.  The m=4
winner had -0.1294, a passing certificate and a tail plateau of 0, so
it was accepted at depth 20.  The 21-to-25 extension decides whether
it is a real improvement or another catch-up artifact.

Order growth.  The exponent e_n = log2 |G_n| fits a power law
e_n = c n^beta better than a linear law by AIC on the full range and
on most windows, with beta between 0.63 and 0.83.  The derived
subgroup data settle the question differently.  Its exponent gains
exactly 2 every four levels from 8 to 24, and |G_n| = 32|G_n'| for
n at least 16, so the order grows exponentially at about the square
root of 2 per level.  The power-law fit on e_n is therefore most
likely distorted by the early transient, when the abelianization
itself was still growing.  With alpha stable at 0.77 through levels
22 to 25, the class growth is exponential at about 0.27 per level,
below the tower's 0.32 but not subexponential.  The subexponential
reading now requires alpha to keep falling as |G'| grows, which the
last four levels do not show.  The module orbit structure is the
test.

Tower mapping search.  The cloud tower's levels 13 to 15 were used as
the target of a cross-entropy search over the m-bit template, seeded
with the exact lift of the m=4 champion.  The target path is
(order, classes) = (512, 32), (1024, 34), (2048, 38), the profile of
the extended cloud.  At m=5, m=8 and m=10 the search returned the seed
itself at cost 0.5144 in every generation.  The best machine has
classes [32, 40, 40] and orders [512, 1024, 1024], so the residual is
the level-15 order, 1024 against the target 2048, together with the
level-14 class excess, 40 against 34.  The mutations sampled around
the champion lift never traded one for the other, so the cloud tower's
path is not reached by this search at any of the three sizes.

The stall has a structural explanation.  The champion lift's effective
dynamics is three-dimensional: its reachable states repeat bits 2 and
3, and columns 3 and above decouple because a[x][2] = 0.  Flipping any
single bit at column 3 or above, or all of them together, leaves the
level data up to 15 unchanged, while flips in columns 0 to 2 change it
or break the tower.  The decoupling is not a low-level accident: the
low bits 0 to 2 never use a higher bit, the output ignores every bit
above 2, and the higher bits never feed back, so they are passive
decorations at every level.  The lifted machine induces exactly the
same tree automorphisms as its 8-state low core at all depths.  The
target levels 13 to 15 depend only on that core, and the extra columns
of the larger templates are exact flat directions of the whole action,
not new reach at deeper levels.

Cloud-extension champion candidate.  The winner of the cloud lifting
on the mutated m=4 champion is recorded in
`champion_cloud_extension.json`, with the construction script
`cloud_tower_g13_record.g` and its log.  The parent is the champion's
level-13 group G13, order 512 with 32 classes, abelianization
C_2 x C_8, derived subgroup 32, center 2, nilpotency class 6 and cloud
16:320, 32:112, 64:56, 128:20, 256:2, 512:2.  The scan has dim H^2 = 6
and 64 central C_2 extensions.  The minimum split set is 1, attained
by twelve codes 22, 23, 26, 27, 28, 29, 48, 49, 54, 55, 60 and 61.
The greedy choice is code 22, coefficients [0, 1, 1, 0, 1, 0], with a
unique split class of size 16 and centralizer 32, so
k(E) = 32 + 1 + 1 = 34.  The extension E14 has order 1024 and 34
classes, abelianization C_2 x C_8, derived subgroup 64, center 2,
nilpotency class 7 and cloud 16:640, 32:192, 64:144, 128:40, 256:4,
512:2, 1024:2.  The recursive greedy tower continues with E15 (code
16, minimum split 3, order 2048, 38 classes), E16 (code 16, minimum
split 1, order 4096, 40 classes) and E17 (code 2, minimum split 24,
order 8192, 65 classes).  The orders double at every level, exponent
1.0, the abelianization stays C_2 x C_8 through E16, and the center
rises to C_2 x C_2 at E17.  The tower 32, 34, 38, 40, 65 beats the
champion's 32, 40, 40, 56, 56 at levels 14 to 16 and loses at level
17, 65 against 56.

Extended cloud tower and the subexponential test.  The greedy
min-split tower was extended to level 20.  The levels 18, 19 and 20
have orders 16384, 32768, 65536 and classes 124, 164, 268, with split
sets 58, 39 and 103.  The full sequence is 32, 34, 38, 40, 65, 124,
164, 268 over levels 13 to 20.  The derived subgroup doubles at every
level, 1024, 2048, 4096 at the last three, so alpha = log k / log |G'|
is 0.848 at level 14, falls to 0.665 at 16 and then stays at 0.67 to
0.70 through level 20.  The class rate is 0.304 per level over 13 to
20 and 0.472 over 17 to 20.  The last jump ratios are 1.63, 1.91,
1.32 and 1.63, not decaying to one.  All 64 extensions at G13 were
also scanned: the split count is 1, 7, 19, 25 or 31, the derived
subgroup has order 64 for sixty codes and 32 for four, and alpha is
minimized exactly by the min-split codes, S = 1, k = 34, alpha 0.848.
The subexponentiality policy of minimizing alpha therefore agrees with
the greedy rule at the first step, and the refined tower is
exponential.  The conditions for subexponential class growth, jump
ratios tending to one and alpha tending to zero, fail at levels 17 to
20.  This construction does not contain the desired object.

Explicit product automaton.  The full product automaton of the
champion with W3 was built over the 4-letter alphabet: 136 states,
namely 17 champion states (the 16 states plus an added identity) times
the 8 states of the W3 Mealy automaton, with generators (g, id) for the
champion and (id, k) for the seven rooted swaps of W3.  The first
table assigned the W3 root swap to the identity state instead of tau,
so the K factor lost its root swap and the level-3 order came out 64
instead of 128.  After the correction, GAP gives orders 512, 1024,
1024 and 4096 and classes 80, 100, 100 and 220 at levels 3 to 6, with
the second derived subgroup of order 2 at every level.  This is exactly
G_n x W3 with |G_n| 128 and 20 k(G_n).  The analysis is confirmed, and
the corrected construction is recorded in nonmetabelian_analog.json.

Product-space search.  The verified 136-state product automaton was
relabelled with the nine generators first and used as the seed of a
table cross-entropy over the 4-ary tree.  The C core with q=4 and
ngens=9 reproduces the product with W3 at levels 4 to 7: orders 1024,
1024, 4096, 4096 and classes 100, 100, 220, 220.  The reference is
17 k(G_n), so the seed is above it and the search looks for machines
below.  In eight generations of eight samples no machine passed the
below-reference guards.  A local-mutation rerun with alpha 0.99, about
five flips per sample instead of fifty, and ten generations of ten
samples also found no machine below the benchmark.  The product
benchmark is not beaten in the product space either.  The
non-metabelian reference line is closed in both the binary 16-state
space and the product space.

Non-metabelian reference search.  The product benchmark 17 k(G_n) was
used as the reference of the action, with the 9 non-metabelian
16-state seeds and the table cross-entropy.  At a level-6 horizon the
search found a machine with score -1.1868, apparently beating the
product, but the evaluation to level 12 shows a finite order-32
metabelian group with the class number flat at 11 from level 6, so it
is a trap.  With the horizon at level 15 and a reach-level-12
requirement, only one machine is valid in twelve generations, with
score +0.1071.  It is below the product reference at level 15 (log
ratio -0.19) but its relative log rises from -2.8, so it is catching
up, not improving.  The reference search in this binary space does not
produce a genuine non-metabelian machine beating the product
benchmark.  The remaining version is the product-tree space with the
product itself as the seed and the non-metabelian guard inside the
loop.

Finite non-metabelian factor search.  All 2328 groups of order 128
were scanned.  Fourteen are non-metabelian, and the minimum number of
conjugacy classes among them is 17, at SmallGroup(128,134).
IsomorphicSubgroups finds seven embedding classes of this group in W4,
the automorphism group of the binary tree at depth 4, so it is a
realizable finite self-similar factor.  The product of the champion
with this factor has class numbers 17 k(G_n) instead of 20 k(G_n) with
W3.  The class-growth rate is still the champion's, but the constant
is smaller, and the product is a non-metabelian seed with controlled
class growth, unlike the explosive m=3 and 16-state seeds.

Non-metabelian subexponential tower.  The class number multiplies
under direct products, k(G x H) = k(G) k(H), so the class-growth rates
add.  Replacing W3 inside the champion product cannot make the product
subexponential: the champion's factor keeps its positive rate.  The
subexponential factor must take the main slot.  The Nottingham
quotients N_n have subexponential class numbers, about n^3 over the
computed range.  Their direct product with W3 has level groups
N_n x W3 and class numbers 20 k(N_n).  At exponents 12 to 18 these are
5460, 6780, 8820, 9180, 13140, 19260 and 23220, still about 20 n^3 and
subexponential, with non-metabelian level groups.  This is a genuine
non-metabelian subexponential class-growth tower, but it is abstract:
the Nottingham tower is not known to be self-similar or finite-state.
The transfer is exact: any subexponential self-similar group K would
give the non-metabelian self-similar object K x W3 with the same
subexponential rate.

Direct non-metabelian joins.  The champion was attacked directly by
joining it with finite and infinite automorphisms.  The reflection
sigma = (12)(sigma, sigma) gives the champion's own level groups at
levels 3 to 7, so it is already present.  The root swap tau doubles
the orders (4, 16, 16, 64 against 4, 8, 8, 32) and doubles the class
numbers (4, 10, 10, 22 against 4, 5, 5, 11) and stays metabelian.  The
finite group D8 = C2 wr C2 of rooted automorphisms gives orders 16,
128, 128, 1024 and classes 10, 32, 32, 82 against the champion's 4, 5,
5, 11, and the level groups are still metabelian at levels 3 to 6.
The adding machine is non-metabelian from level 5 (the second derived
subgroup has order 256), but it is explosive: order 131072 and 212
classes at level 5, order 4.29e9 and 94336 classes at level 6.  The
semidirect or direct product of a metabelian group with a metabelian
finite group is metabelian, and the non-metabelian joins explode, so
the direct join route does not produce a slow non-metabelian analog.

Longer horizon.  The guarded non-metabelian search was rerun with the
horizon at level 15 and the requirement that the machine reach level
12.  No machine passed in ten generations of sixteen samples.  The
non-metabelian seeds die before level 12, and the deep survivors are
metabelian.  A direct diagnostic on the 1522 level-10 m=3 candidates
shows 1386 reach level 12 and none has fewer than 32 classes there,
which is exactly the champion's value.  The champion is at the
class-number minimum at level 12 in this family, so there is no deep
machine to beat it and the longer-horizon target is empty.  The
champion-reference search line is closed.

Guarded non-metabelian search.  The corrected objective is the
strongest form of the champion-reference programme: the machine must
reach level 8, the order must at least double over the window, the
class number must still grow in the last entries, k must be at most
order^0.9 so abelian machines are rejected, and the final relative
class number must be below the champion's.  With the nine
non-metabelian 16-state seeds and ten generations of sixteen samples,
no machine passes in any generation.  The corrected objective is not
met anywhere in the sampled non-metabelian neighbourhood.  The
champion-reference search line is closed in this form.  The remaining
routes are a direct non-metabelian construction or the write-up of the
structural results.

Larger m: 16-state champion-reference search.  The general 16-state
table space was seeded by the nine non-metabelian machines from the
random level-6 scan, with the champion class numbers levels 1 to 15 as
reference and the finite-plateau and strict-growth guards (12
generations of 16 samples, alpha 0.9).  The best score is 0.2198
against the champion's zero.  The best machine is abelian: derived
subgroup trivial at levels 6, 8 and 10, orders and classes
1, 1, 2, 2, 2, 4, 8, 16, 32, 32, 64, 128, 256, 256, 512.  It is below
the champion in log ratio up to level 7, crosses at level 8 and
reaches +2.5 by level 15.  The low-level advantage is a trap, not an
asymptotic improvement.  The non-metabelian seeds themselves score
0.64 and above, and the search did not turn them into a champion
beater.

Bounded-activity champion-reference search.  The general 8-state
table space has activity at most 8 at every level, so the sections
never spread across the tree.  It contains both the metabelian champion
core and the 48 non-metabelian m=3 seeds.  The table cross-entropy with
the champion class numbers at levels 1 to 15 as reference (12
generations of 16 samples, alpha 0.9) first found a score of -0.3932,
but the machine is a finite order-32 group with classes flat at 11 from
level 3, so the strict-growth guards (the order must double over the
window and the class number must still grow in the last entries)
reject it.  With the guards the best score is 0.1273, and that machine
is abelian: derived subgroup trivial, order and class number doubling
every two levels.  The non-metabelian seeds score 0.42 and above.  No
genuine machine beats the champion in this family yet.

Champion-reference non-metabelian search.  The champion's class
numbers at levels 1 to 15 were used as the reference of the relative
action, exactly as the natural tower was used before.  The atoms are
the nine non-metabelian 16-state machines found in a random scan of
3000 tables, where 134 survive level 6 with order at most 2000 and
nine are non-metabelian.  The table cross-entropy with local sampling
(alpha 0.9, 8 generations of 12 samples) improved the best seed score
from 0.64 to 0.4056.  The champion's own score is zero, so no sampled
machine beats the champion on the relative action.  The seeds are
below the champion at levels 1 to 4 in some cases, but they jump above
it at levels 5 and 6, and the search did not remove the jump.  The
seeds and the scans are saved in nonmeta_seeds_d16.json,
scan_d16_level6_survivors.json and the two m=3 scan files.

Metabelian orbit bound.  For a finite metabelian group G with abelian
derived subgroup M = G' and abelianization A = G/G', the conjugacy
classes inside M are the A-orbits on M.  Every orbit has size at most
|A|, so k(G) >= |M|/|A|.  If |A| is bounded and |M| grows
exponentially, then k grows exponentially at the rate of |M|, and the
exponent alpha = log k / log |G'| satisfies alpha >= 1 - log|A|/log|M|,
so alpha tends to one.  The m=4 champion is metabelian at every
computed level, with |A| = 32 from level 16.  Its ratio
k/(|G'|/|A|) falls from 16 at level 18 to 5.5 at level 25, so the
bound is tightening.  The observed alpha near 0.77 is a transient.
The champion's asymptotic class rate is at least the derived-subgroup
rate, about 0.385 per level in the natural log, and its class growth
cannot be subexponential.  The same bound rules out the whole
metabelian basin of the bitwise and affine templates.

Non-metabelian seed scan.  All 32768 m=3 template machines were
evaluated to level 6.  Of these, 5838 have order between 64 and 2000
and at most 100 classes.  A random sample of 300 contains 48
non-metabelian machines, 16 percent.  The best non-metabelian one has
order 1024, derived subgroup 128, abelianization 8 and 37 classes, so
k/(|G'|/|A|) = 2.31, far below the metabelian champion's ratio at the
same order.  But the seeds are explosive: they reach only level 6 or
7, the order jumps by a factor 4 to 16 at the next level and the
class number from 37 to 94.  A second scan to level 10, with order cap
5000 and class cap 500, leaves 1522 machines, and a 352-machine
sample, including every big-order machine, is entirely metabelian at
level 6.  Within the bitwise template the slow surviving machines are
metabelian and the non-metabelian machines are explosive.  The
subexponential object, if it exists, is not in this family.

This is the last cloud candidate.  It is an abstract central-extension
tower, not the level tower of a self-similar group.  The exact
mapping search stalled at the champion lift at m=5, 8 and 10 with cost
0.5144, and the rate-invariant search, which allows bounded-factor
changes of the level data, stalled at the same lift with cost 0.3391
at all three sizes.  The m=4 projected champion remains the best
realised automaton candidate, with 32, 40, 40, 56, 56 at levels 13 to
17.

Open-chain template.  The cyclic wrap of the bitwise template was
replaced by an open chain, so the top bit has no neighbour and the old
top coefficient a[x][m-1] becomes the coupling from the new bit into
the old top.  This is the structural fix for the passive new columns.
The cloud reference search over levels 13 to 15 was run at m=4, 5, 8
and 10.  Every run returned the champion lift at cost 0.0256 in every
generation.  The only machine found below the seed had classes flat at
40 with orders 1024, 1024, 1024, which is a finite plateau; a guard
requiring the order to at least double over the two steps rejects it.
The coupling does not unlock the levels: a single flip of a[x][m-1] or
of b[x][m] leaves levels 13 to 15 unchanged because a[x][2] = 0 blocks
the chain from bit 3 into the core, while flipping a[x][2] alone
destroys the tower and returns no level data.  The new knob is gated
by the core's top coupling, and the cross-entropy cannot cross the
barrier.

Full table space.  The full 16-state table space was tested in two
ways.  The exhaustive one-entry sweep changes every single transition
and every single output permutation of the champion table, 496
neighbours, screens them at level 10 and evaluates the survivors at
levels 13 to 15.  Of the 496, 272 survive the screen and 266 are valid
at the cloud levels.  The best cost is 0.0256, the champion's own
cost, tied by many neighbours.  No one-entry change improves the cloud
action.  A prefilted cross-entropy over the full tables produced no
valid mutant in a small run, because random table mutations blow up
before the cloud levels.  The unfiltered batches are intractable
because the automaton_action wrapper sends order-cap hits to GAP.

Affine template.  The affine F_2^m template allows an arbitrary
matrix L_x, an arbitrary translation t_x and one output form per
state, and contains the champion exactly.  The cloud-reference
cross-entropy was run at m=4 (45 bits), m=5 (66 bits) and m=8 (153
bits).  At m=4 and m=5 every generation returned the champion at cost
0.0256.  At m=8 every generation had no valid machine.  The affine
couplings do not reach the cloud band either.

The economical candidate passes the long window at levels 14 to 19
with strict growth, but its relative slope there is +0.067, so it does
not beat the tower.

Cross-size embedding.  Zero filling the new bit is an exact embedding
of the m machine into m+1 exactly when a[x][m-1] = 0 for both
generators, because the new bit replaces bit 0 as the neighbor of the
old top bit.  The m=3 champion has top coefficients [0, 0], and the
zero fill at m=4, 5 and 8 reproduces the exact sequence [2, 5, 5, 10,
11, 13, 13, 26, 28, 32].  The economical candidate has [0, 1], and its
m=11 zero fill collapses to [1, 2, 4, 4, 8, 8, 8, 8, 16, 16, 16].  A
nested template would need an open chain in place of the cyclic
neighbor map.

### Scans and status

- Binary two-state and three-state fast scans are validated.  The
  three-state levels 1 to 5 data are in `scan_binary_d3_fast.csv`.
- The ternary two-state scan is partial.  Levels 1 to 3 are complete.
  Level 4 has 594 C rows and 582 GAP fallback atoms pending.  The
  fallback completed no shard in more than twenty minutes because
  chunks of 50 atoms with a 180 s timeout let one slow atom block the
  chunk and trigger repeated bisection.  The fix is a smaller chunk,
  now set to 8, or a work queue.  The partial data are preserved in
  `scan_ternary_d2_partial.csv` with 4123 rows.
- The tower-seeded ternary search is waiting for the completed scan.

### Open items

1. Restart the ternary scan with the smaller fallback chunk.
2. Make the template cross-entropy pass the m = 2 and m = 3 exhaustive
   validations before trusting any large-state result.
3. Rerun the d = 64 and d = 256 template searches, then extend the
   candidates with the growth certificate.
4. The certification caveat remains: finite-level data can rank
   candidates but cannot prove subexponentiality.

## Atlas v0: invariant-first database of self-similar presentations

The atlas shifts the programme from searching for a single subexponential
object to building a reusable, certified database of self-similar
presentations and their level-wise cohomological invariants.  The design
rule is that the database stores invariants and generators, never the
level groups themselves.  A presentation is a recipe (a symbol sequence,
a template parameter point, a factor product, or a small state table),
the Mealy automaton is expanded on demand, and the level groups are
recomputed from it.  The stored data are layered: the sources, the cheap
growth column (order exponent, class number, abelianization, derived
length, metabelianity, center), the sparse site data (centralizer
spectrum, exact cloud kernel, extension profile, twist pair, orbital
complex, Gibbs barcode), the separation matrix, and the provenance.
Invariant objects are canonically serialized and content-addressed, so
repeated spectra and shared factors are stored once.  For p-groups the
order is stored as its exponent, and rational invariants as integer
numerators over a shared denominator.

The first hour is the feasibility phase.  `results/atlas/atlas_run.py`
generates one GAP shard per presentation and runs a pool of eight
processes, one per core.  Each shard appends a TSV line per completed
level, so a timeout or crash loses only the running level, and a monitor
thread records the load average and available memory every ten seconds.
The presentations are the five generalized Grigorchuk groups
`(012)^infty`, `(0)^infty`, `(01)^infty`, `(001)^infty`,
`(002)^infty`, the Basilica group, the Hanoi group on three pegs, the
Gupta-Sidki group, the Fabrykowski-Gupta group, and the m=3 and m=4
champions.  The run covers levels 1 to 6 with a class cap of one
million and a per-shard timeout of 900 seconds.

The first-hour evidence is already positive.  The standard Grigorchuk
group gives level 4 with order 4096 and exactly 61 classes, matching the
paper's certificate, with centralizer spectrum
`16:1792, 32:768, 64:768, 128:608, 256:112, 512:32, 1024:12, 2048:2,
4096:2`.  The `(001)^infty` and `(002)^infty` presentations agree at
every computed level, as they must.  Hanoi level 2 gives order 648, 14
classes and a second derived subgroup of order 108.  Gupta-Sidki level 3
gives order 2187, 59 classes and a second derived subgroup of order 3.
Levels whose order exceeds the cap are recorded as `ORDERCAP` (the
Grigorchuk levels 5 and 6 have orders 2^22 and 2^42, the Hanoi levels 3
and 4 have orders 8.16e8 and 1.63e27, and Fabrykowski-Gupta level 5 has
order about 1.33e39), which is itself useful: the order cap is the
boundary of the cheap region.

Two implementation facts are now documented.  GAP's `Print` wraps very
long integers across lines, which corrupted the TSV rows for the huge
orders; every numeric field is now written through `String(...)`.  The
GAP `Runtime` values are milliseconds and the collector converts them
to seconds in `atlas_v0.json`.  The first-hour process was launched with
the pre-fix scripts, so its huge-order `ORDERCAP` rows may be split; the
rerun with the fixed writer is the clean version, and a targeted class
cap will compute the Grigorchuk level 5 (order 2^22, the paper's 619
classes).

The next layers are the site data of the five constructions for the
presentations that survive the cheap filters, the separation matrix of
first distinguishing levels, the growth fingerprint
`(k_n, |G_n'|, |G_n/G_n'|, alpha, k/(|G'|/|A|), derived length)`, and
the heuristic growth classifier trained on the exhaustive m=2 and m=3
ground truth.  The full schema, the protocol and the run command are in
`results/atlas/README.md`.

## The atlas after the family sweep: prediction, site necessity, and the 13 classes

The hour sweep of the generalized Grigorchuk family ran the 363 words
over `{1,2,3}` of length 1 to 5 at levels 1 to 5 with eight workers and
a 3600-second deadline.  The queue drained in 460.6 seconds, so the
deadline never fired.  Every presentation produced all five levels.
The collector groups the presentations by the tuple of order, class
number and spectrum at each level and found 13 unique fingerprints,
with sizes 54, 30, 30, 30, 30, 24, 24, 24, 24, 24, 24, 24, 21.  The
class names show the letter-relabelling symmetry, and repetitions of a
period merge because they define the same infinite sequence.  The
grouping is the cheap fingerprint's equivalence at levels 1 to 5.  All
five sites agree within each class, which is consistent with the
classes being isomorphism classes but does not prove it.

The prediction layer fits `log k` against the level over the last up to
five OK levels with two competing models: a line in the level and a
line in `log |G'|`, the latter a power of the derived subgroup.  The
power model is the stable one for the irregular level sequences.  The
case `grig001` shows why.  The level-linear fit gives 1.71 per level,
the power fit gives 1.68, and the quadratic next-step forecast gives
4.35, an overfit of the last jump.  The database stores both model
rates and selects the one with the higher `R2`.  The quadratic stays
only as a trend diagnostic.  For metabelian groups the orbit-bound
floor `derived_rate - abelian_rate` is stored separately and the
eventual rate is the larger of the forecast and the floor.

The family classes give the following rates per level (natural log,
one representative per class, lambda the factor per level and doubling
the number of levels per class-number doubling):

| representative | rate | lambda | doubling | trend | floor | eventual | confidence |
|---|---|---|---|---|---|---|---|
| grig_122 | 1.231 | 3.42 | 0.56 | accelerating | - | 1.231 | 0.87 |
| grig_12 | 1.440 | 4.22 | 0.48 | accelerating | - | 1.440 | 0.92 |
| grig_112 | 1.678 | 5.36 | 0.41 | accelerating | - | 1.678 | 0.98 |
| grig_121 | 1.159 | 3.19 | 0.60 | decaying | - | 1.159 | 0.96 |
| grig_123 | 1.397 | 4.04 | 0.50 | accelerating | - | 1.397 | 0.92 |
| grig_1112 | 1.452 | 4.27 | 0.48 | accelerating | - | 1.452 | 0.96 |
| grig_1122 | 1.114 | 3.05 | 0.62 | accelerating | - | 1.114 | 0.95 |
| grig_1123 | 1.397 | 4.04 | 0.50 | accelerating | - | 1.397 | 0.95 |
| grig_1213 | 1.415 | 4.12 | 0.49 | accelerating | - | 1.415 | 0.92 |
| grig_1222 | 0.925 | 2.52 | 0.75 | decaying | - | 0.925 | 0.97 |
| grig_1232 | 1.422 | 4.14 | 0.49 | accelerating | - | 1.422 | 0.92 |
| grig_1233 | 1.176 | 3.24 | 0.59 | accelerating | - | 1.176 | 0.97 |
| grig_1 | 0.529 | 1.70 | 1.31 | decaying | 0.555 | 0.555 | 0.97 |

The strongest class is `grig_112`, the `(001)` class, at 1.678 per
level, a factor 5.36 per level and a doubling every 0.41 levels, with
confidence 0.98.  The slowest non-metabelian class is `grig_1222` at
0.925 per level.  The metabelian class `grig_1` has empirical rate
0.529 and floor 0.555, which binds: the orbit bound already forces the
asymptotic rate to exceed the finite-level fit.  The deeper v0 window
for the same group, `grig0` at levels 1 to 6, gives 0.489 and a floor
0.693, so the six-level estimate raises the bound.  The champions
`champ_m3` and `champ_m4` have rates 0.270 and 0.233 per level with
doubling times 2.57 and 2.98 levels and floors 0.139 and 0.208 that do
not bind at this horizon.

The site pass computed the orbital rank and the Gibbs barcode at every
collected level: 50 level rows for the eleven v0 presentations in 6.0
seconds and 1,815 rows for the 363 family presentations in 222.8
seconds, with no failed shard.  The full database has 374
presentations, 9,325 site-level rows and 348,755 pair-site comparisons,
and builds in 3.0 seconds.  All five sites are populated for all 374
presentations.

The separation layer answers the site question exactly.  A site is
necessary for a presentation when another presentation exists that the
site alone separates, with full witnesses when all five sites are
populated and provisional witnesses otherwise.  The witness count is
zero for every site, full and provisional.  The pairwise structure is
rigid.  No pair is separated by one or three sites.  The counts are
5,455 pairs with no separating site, 6,001 pairs separated only by
level growth and cloud, 56,072 pairs separated by growth, cloud,
extension and orbital, 535 pairs separated by growth, cloud,
extension and gibbs, and 1,688 pairs separated by all five.  The 5,455
zero pairs are exactly the within-class pairs of the 13 Grigorchuk
fingerprint classes: the connected components of the zero graph are
those 13 classes, with the v0 aliases merged (`grig012 = grig_123`,
`grig01 = grig_12`, `grig001 = grig_112`, `grig002 = grig_113`,
`grig0 = grig_1`), plus the six non-family v0 presentations as
singletons (`basilica`, `hanoi3`, `gs3`, `fg`, `champ_m3`, `champ_m4`).
Growth and cloud separate exactly the same 64,296 pairs, and no finer
site splits a growth+cloud tie.  The extension site is the strongest
refinement with 58,295 pairs, always together with growth and cloud,
then orbital with 57,760 and gibbs with 2,223.

The empirical answer is therefore precise and negative for the current
horizon.  At levels 1 to 5 the generalized Grigorchuk family does not
force the finer sites.  The 13-class partition is already the growth
partition, so the five-site fingerprint adds redundant evidence, not
new classes.  The finer sites become necessary only when a pair
appears with tied growth and spectra but different extension, orbital
or barcode data.  The view `v_pair_summary` is the detector.  A pair
with `separating_sites = 0` is a tie to resolve with a deeper level or
a longer word, and a pair with `separating_sites = 1` names the one
site doing the work.  The next sweep should search for such ties, for
example longer words, presentations with the same level orders but
different subgroups, or the `D8`/`Q8` product family where the
extension site is known to separate.  The coverage picture is
different: 350 of the 374 presentations have all five sites firing,
and the 24 exceptions are the metabelian class (the 21 family names,
`grig0` and the two champions), where the level kernel is abelian.

The files are `family_sweep.py` and `family_sweep.json`, `site_pass.py`
and `sites_v0.tsv`/`sites_family.tsv`, `atlas_db.py` and
`atlas.sqlite`.  The views and the query examples are documented in
`results/atlas/README.md`.

## Relations between atlas entries, gated to the plausible set

The relation layer stores typed maps between presentations.  The table
`relation` carries `alias` (same GAP construction, identity map),
`letter_symmetry` (primitive-period reduction plus a letter
permutation, with the permutation in the map field), and the kinds
reserved for the next phases: `level_isomorphic`, `embedding`,
`quotient` and `direct_product`.  The table `presentation_class`
carries two partitions: `site` classes are the connected components of
the zero-separation graph, and `symmetry` classes are the components of
the alias and letter-symmetry relations.  The views are
`v_relations`, `v_group_relations`, `v_group_classes`,
`v_class_members` and `v_group_relation_counts`.

The population is gated on the prefilter.  Only entries with
`may_be_subexponential = 1` receive relations and class rows.  The
current atlas has zero candidates, so the relation tables are empty by
construction.  The machinery was tested on a copy of the database with
six entries forced plausible (`grig_112`, `grig_113`, `grig012`,
`grig_123`, `champ_m3`, `basilica`), and it produced the expected
alias and letter-symmetry maps, the site classes and the symmetry
classes.  The test copy is `/tmp/atlas_test.sqlite` and does not touch
the atlas.

The symmetry analysis of the 363 family words is informative even
though the relation layer is gated.  Period reduction and letter
relabelling give 58 classes.  The five-site zero graph merges those 58
classes into the 13 site classes.  The extra merges are empirical, not
proven isomorphisms, which is why the site class and the symmetry class
are stored separately.

For the next search the constraint is to spend compute only on
families that could plausibly have non-exponential level class growth.
The classical named families are out under that constraint: the
generalized Grigorchuk family, Basilica, Hanoi, Gupta-Sidki and
Fabrykowski-Gupta are all level-wise exponential at the computed
levels, with rates between 0.9 and 2.0 per level.  The plausible
targets are the small automata universes, which are finite, exhaustive
and can be screened by the prefilter.  A state of a binary Mealy
automaton has one root permutation (2 choices) and a transition into
the n states for each of the 2 letters, so the number of n-state
binary automata is (2 n^2)^n.  This gives 64 two-state binary
automata, 5832 three-state binary automata and 1,048,576 four-state
binary automata.  With a three-letter alphabet the per-state choices
are (6 n^3), giving 2304 two-state ternary automata and 4,251,528
three-state ternary automata.  The three-state binary universe is
small enough to exhaust in one short run, and the two-state ternary
and four-state binary universes are within reach of the C core with a
level-1/2 fingerprint dedupe.  The word-length
conjugacy growth literature is a different metric: Fink proves
subexponential conjugacy growth for the Grigorchuk group in the
word-length sense, while the atlas measures the level class numbers,
which are exponential for that group.

## The exhaustive 3-state binary universe

The 3-state binary sweep in `automata3_sweep.py` enumerated the full
universe of 5832 invertible automata, evaluated levels 1 to 4 with an
order cap of one million, and covered all 5832 automata in 72 seconds
with no missing batch and no ORDERCAP level.  The 23,328 level rows
collapse to 42 unique level fingerprints.  The prefilter labels 6
finite, 23 orbit_bound and 13 heuristic_rate, with no candidate.  The
lowest class rates in the universe are 0.693 for the adding machine
(classes equal to the group order at every level), then 0.807, 0.837
and 0.948 for the three non-metabelian classes.  Every 3-state binary
group is exponential at levels 1 to 4.  The complete universe is
therefore a negative result for this horizon, not a sampled one.

The collector first crashed with a KeyError because the feature
function read `d2` while the collected rows use `derived2`.  The fix
was one key name, and the collector was rerun on the completed batch
TSVs, so no group was recomputed.

The site pass on the 42 representatives (168 level rows, 22 seconds,
four workers) completed the five-site data for all 416 presentations.
The site necessity then changed in an informative way.  The eight
provisional extension witnesses from the incomplete data disappeared:
once the Gibbs barcode was computed, the tied pairs were separated by
both extension and Gibbs, so neither site was the unique separator.
The Gibbs site became the unique separator for 94 pairs and 49
presentations, with full witnesses.  The examples are
`a3_0692245f3f` against the metabelian Grigorchuk class (`grig_1`,
`grig0` and the rest of that class) and `a3_d6047acb3c` against
`basilica`.  In those pairs the four group-level sites agree and the
barcode differs, so the Gibbs site is doing presentation-level work
that no group-level site can do.  These are the first full
site-necessity witnesses in the atlas, and they confirm the intended
role of the Gibbs barcode as a presentation invariant.  The strict
view `v_all_sites_necessary` remains empty because no group-level site
is ever the unique separator.

The workload stayed bounded.  The sweep ran at eight workers and the
load average peaked at about eight on the eight cores, with about 28
GB of memory available.  The GAP processes were reniced to priority 10
when the load reached eight, and the machine did not halt.  The whole
sweep took 72 seconds, the site pass 22 seconds and the database
rebuild 3.7 seconds.

## Phase two: class-poor census and wreath towers

The class-poor census ran every SmallGroups group of order 2 to 255,
7011 groups, and recorded the class number, abelianization, second
derived order, center, spectrum and the class exponent
`alpha = log k / log |G|`.  The run took 221 seconds with eight niced
workers.  The class-poor record holders are PSL(2,7) at order 168 with
six classes and alpha 0.350, the order-200 group (200,44) with eight
classes and alpha 0.392, A5 at order 60 with five classes and alpha
0.393, and two order-168/120 near-simple groups at alpha 0.406.  The
p-groups are not class-poor: the best order-128 group has alpha 0.544
and the best order-243 group has alpha 0.536.  The seeds are the
simple and near-simple groups.

The tower scan used all 86 transitive groups of degree 2 to 8 as bases
and built the iterated wreath product `G_n = A wr G_{n-1}`, the level
quotients of the self-similar closure.  It evaluated levels 1 to 6
with the five-million order cap, in 136 seconds.  There are no
prefilter candidates.  Eleven towers have a decreasing class exponent.
The lowest last-level exponents are A4 at 0.351 (trend -0.207, class
rate 2.97), the degree-5 dihedral base at 0.386 (-0.216, rate 3.95),
the degree-6 base of index 2 at 0.411 (-0.202, rate 4.06) and S3 at
0.431 (-0.182, rate 1.99).  The largest exponent drops are C3 at
-0.480, C2 at -0.477 and C4 at -0.354, but their last exponents remain
0.52 to 0.65.  Every measured tower keeps a positive class rate
between 1.56 and 7.19, so the class-poor mechanism lowers the exponent
without producing a subexponential candidate at this depth.  The
lowest-alpha seeds, PSL(2,7) and A5, have level-2 orders far beyond
the cap: A5 wr A5 has order 60^6 about 4.7e10.

The tower collector first crashed because the failure dictionary used
tuple keys and `json.dump` requires string keys.  The fix converts the
keys with `name_of` and reruns the collector on the completed shard
TSVs, so nothing was recomputed.  The census collector completed
normally.

A site pass on the 86 tower representatives (100 level rows, 54
seconds, four workers) completed the five-site data for all 502
presentations.  The extension site gained a full group-level witness:
`tw_8_2` against `tw_8_3`.  Both are order-8 abelian level groups with
eight classes, the same spectrum, the same orbital rank and the same
barcode, but their abelian invariants are C2 x C4 against C2^3, so the
extension site is the unique separator.  The Gibbs site has 124 full
witnesses over 76 presentations.  The strict all-five view is still
empty, but the per-site layer now has both a group-level witness
(extension) and presentation-level witnesses (Gibbs).

The phase-two conclusion is that class-poor wreath towers reduce the
class exponent but do not cross into subexponential growth at the
measured depth.  The next step is the extension recursion
(`ConjugacyLiftProfile`) for the deep class-poor seeds, or a
growing-rank construction whose level quotients are simple-like groups
with `k = |G|^{o(1)}`.

The database now has 502 presentations, 10,665 site-level rows and
628,755 pair comparisons, and builds in 5 seconds.  The candidate set
is still empty, so the relation layer remains gated and empty.  The
census and tower runs overlapped at the end; the load average briefly
reached about 11 on the eight cores, with about 28 GB of memory
available, and both runs were under `nice -n 10`.  The load fell back
to 2.4 once they finished, and the machine did not halt.

## The class exponent, the 2-state ternary universe, and the degree correction

The growth table now stores `alpha_g = log k / log |G|` and
`abelian_rank`, the number of invariant factors of the last
abelianization.  Across the 426 presentations with a level exponent,
the smallest `alpha_g` at depth at least two is 0.351 for the A4 tower,
then 0.386 for the degree-5 dihedral tower and 0.408 for Hanoi.  The
family classes sit at 0.422 and above and the 3-state binary classes at
0.482 and above.  Exactly one presentation has an order rate at most
0.02, and it is the finite class.  The correlation of `alpha_g` with
the order rate is -0.67 and with the abelian rank is -0.57.  Faster
order growth and a larger abelianization lower the exponent, but no
presentation has slow order growth with growing classes.  This is the
empirical form of the dichotomy question.

The generalized scanner `automata_scan.py` handles any n-state,
d-letter Mealy universe with the count (d! n^d)^n.  The 2-state
ternary universe is complete: 2304 automata at levels 1 to 4, 34
unique fingerprints, 20 heuristic_rate, 9 finite and 5 orbit_bound,
zero candidates, in 42 seconds.  The lowest class rates are 0.693 for
two classes, one metabelian and one non-metabelian, then 0.771.  The
2-state ternary universe is exponential at this horizon, like the
3-state binary one.  The 4-state binary universe (1,048,576 automata)
was launched with 525 batches, six niced workers, an order cap of one
million and a two-hour deadline; it is still running.

The first 2-state ternary site pass exposed a methodological error.
The 3-state binary and 2-state ternary runs share fingerprint hashes
for presentations with identical level groups, for example the trivial
and C2 classes, and the orbital site appeared to be a unique separator
between `a3_*` and `a2t_*` pairs.  The orbital rank is an invariant of
the action on the level points, and a binary presentation acts on 2^n
points while a ternary presentation acts on 3^n points, so the two are
not comparable at the same level index.  The `presentation` table now
has a `degree` column, and the pair comparison marks every cross-degree
pair undecidable.  The artificial orbital witnesses disappeared, and
the corrected witnesses are the extension pair `tw_8_2` against
`tw_8_3` and 124 Gibbs pairs over 76 presentations, all same-degree.
The strict all-five view remains empty.

The database now has 536 presentations (414 binary, 39 ternary, and
the tower degrees 4 to 8), all five sites populated, 55,762
cross-degree pairs marked undecidable, and a 13.9 second build.  The
4-state binary run is the remaining live computation.

## Optimizing the large-universe sweep

The 4-state binary GAP run was profiled and then stopped.  Per batch
of 2,000 automata the level times were 2.3 seconds at level 1, 7.6 at
level 2, 11.5 at level 3 and 106.8 at level 4, for 128 seconds per
batch.  At 525 batches and six workers the projected wall time was
about three hours, and level 4 alone was 83 percent of it.  The
bottleneck is `ConjugacyClasses` and `CentralizerSpectrum` on pc
groups of order up to one million.

The search's C core (`automata_core.c`, wrapped by `automata_c.py`)
enumerates the level groups and counts conjugacy classes with an orbit
method and OpenMP.  Its selftest passes.  On the same 2,000 automata it
reproduced the GAP order and class numbers exactly, with 0 mismatches
over 83,681 checked level rows from the partial GAP batches.  Level 4
took about one second with two threads instead of 107 seconds.

The fast scan `automata_scan_c.py` uses the C core and a two-stage
screen: levels 1 to 3 for every automaton, then level 4 only for the
shortlist whose three-level class rate is at most 0.8, whose step rate
is decaying, or which has too few levels to decide.  The screen flagged
162,192 of the 1,048,576 automata, 15.5 percent.  The full universe
took 35 seconds with eight threads against the projected three hours,
a factor of about 300.  The levels 1-3 pass costs 0.2, 0.2 and 0.4
seconds per 50,000 automata; the flagged level-4 pass costs 0.1 to 0.2
seconds per 50,000.

The 4-state binary result is 25 unique fingerprints by the level order
and class sequences, zero candidates, and lowest class rates 0.534,
0.545, 0.552, 0.640, 0.657 and 0.693, all heuristic_rate.  The universe
is exponential at levels 1 to 3, with level 4 checked on the slow-rate
shortlist.  The level-4 data for the non-flagged exponential majority
is intentionally absent: the screen exists to find slow growth, not to
fingerprint every fast group.

The remaining optimization is the GAP enrichment of the shortlist and
the unique fingerprints for the spectrum, abelianization and derived
data, which the C core does not provide.  The other code-level
improvements are lazy batch decoding (the GAP driver decoded and held
the whole universe), skipping the spectrum and center at the screening
stage, using OpenMP instead of many GAP processes, and the class-rate
screen itself.

## Compression and the four-state enrichment

The database audit found 45 MB, of which 42 MB was the long-format
`pair_site` table: 23.9 MB of rows and 18.1 MB of primary-key index,
one row per pair and site with the site name and the status text
repeated.  The `site_level` table was 2.65 MB and the `site_summary`
0.62 MB; the 11,260 site-level rows held only 689 distinct signatures
and 1,201 distinct signature-payload pairs.

The packed `pair` table now stores one row per unordered pair with five
small status codes (0 agrees, 1 separates, 2 undecidable) and five
level counts.  Pair storage fell from 42 MB to 6.4 MB.  The
`site_level` table now stores a reference into `site_value`, which
holds the 1,353 unique site-signature-payload triples; the two tables
total 2.2 MB against 2.9 MB.  `VACUUM` at the end of the build
compacts the file.  The 561-presentation database is 9.6 MB, a 4.7x
reduction, and builds in 2.2 seconds.  The views `v_site_separation`
and `v_pair_summary` unpack the packed pair table, so the query
interface is unchanged.  The remaining large objects are the pair
table at 6.4 MB and the site value/level pair at 2.2 MB.  A bitfield
packing of the five statuses and level counts could halve the pair
table, and normalizing the 619 distinct `site_summary` signatures would
save about 0.5 MB, but the first 4.7x is the significant gain.

In parallel with the compression work the 25 four-state fingerprints
were enriched with GAP at levels 1 to 4 and at the orbital and Gibbs
sites.  The enrichment ran four niced workers for 14 seconds and wrote
100 level rows and 100 site rows.  It matches the C screen on every
checked order and class number: 91 checked rows, 0 mismatches, with
the remaining nine level-4 rows belonging to representatives the C
screen did not flag.  The enriched classes are ingested as the source
`automata4b`, bringing the database to 561 presentations.  The Gibbs
site now has 250 full witnesses over 106 presentations, all
same-degree; the extension site keeps its `tw_8_2`/`tw_8_3` witness and
the orbital site has none.  The strict all-five view remains empty and
the candidate and relation layers remain empty.  The enrichment used
four workers under `nice -n 10`; the database build used 2.2 seconds;
the machine did not halt.

The construction relation layer was then populated for all 561
presentations.  There are 5 alias relations and 305 letter-symmetry
relations, 202 site classes and 251 symmetry classes.  The per-entry
views now answer the mapping question directly: `grig_113` maps to
`grig_112` by the period reduction and the letter swap
`1->1,2->3,3->2`, and the site class of `grig_113` contains
`grig001`, `grig002`, `grig_112`, `grig_221` and the rest of the
32-presentation class.  The database with the relation layer is 9.7 MB
and builds in 4.5 seconds.  The relation tables now hold real maps, not
the empty candidate-gated layer.

In parallel, the depth pass is extending the near-miss classes from
the 3-state binary, 2-state ternary and 4-state binary universes from
level 5 to level 8, with an order cap of ten million.  It runs two
niced GAP workers and writes depth_pass.json with the merged level
data and the full class rates.  The 3-state ternary C screen of
4,251,528 automata was started and then stopped: its first batch of
20,000 automata had not finished after about four minutes, because the
ternary level-3 groups are much heavier than the binary ones at the
same level index.  The next attempt should screen levels 1 and 2 for
all automata and level 3 only for the shortlist.  The load is about
nine on the eight cores with the two niced GAP workers, and memory is
at 28 GB.

The depth pass finished in 112 seconds and covered 58 near-miss
classes through level 8.  Seven four-state classes with a zero class
rate were finite, with both orders and class numbers stabilizing, and
the prefilter tags them finite.  The metabelian `a4b_3d21cab95a` had
rate 0.230 against 0.623 but is excluded by the orbit bound.  The one
survivor was `a3_cafed8347d`: a non-metabelian 3-state binary class
with orders 2, 8, 64, 128, 512, 1024, 2048 and 4096, class numbers 2,
5, 16, 20, 35, 43, 53 and 73 at levels 1 to 8, derived second orders
growing from 2 to 32, constant abelianization C2^3 and center 2.  Its
class rate over levels 5 to 8 was 0.241 against 0.711 over the earlier
window, the quadratic forecast was 0.131 and the confidence 0.99.  It
became the first entry in `v_candidates`.

The deep extension to level 16 refuted it.  The class numbers at levels
9 to 16 are 148, 188, 244, 356, 532, 884, 1492 and 2708, and the last
four levels give a class rate of 0.543, not 0.241.  The step rates rise
from 0.40 to 0.51, 0.52 and 0.60, and the prediction reports an
accelerating trend with rate 0.509 and quadratic forecast 0.653.  The
prefilter excludes the class as heuristic_rate and `v_candidates`
returns to zero.  The apparent decay was a four-level window artifact.
The depth pass is now the standard verification step for any candidate:
the finite-window label is a hypothesis, not a result.

The database with the deep levels has 561 presentations, 0 candidates,
310 construction relations, 202 site classes and 251 symmetry classes,
and remains 9.7 MB.

The levels-1-2 three-state ternary screen then completed the whole
universe.  The scan covers all 4,251,528 automata in 294 seconds with
eight threads, evaluating levels 1 and 2 for every automaton and level
3 for 98,397 flagged automata.  The collector groups the automata into
43 unique fingerprints and finds no candidates.  The lowest class rate
is 0.458 over the class `a3t_f4dd6405e3`, a class of 2,124 automata
with order sequence 2, 4, 8 and class numbers 2, 4, 5.  The next rates
are 0.602, 0.602, 0.693, 0.693, 0.733, 0.770 and 0.805.  The ternary
level-2 groups are light and most level-3 evaluations abort at the
order cap, so the whole universe costs less than the level-1-3 screen
of the binary spaces.  The collector crashed after the last batch
because the scan function had no return statement.  All 213 batch
tables were complete, so after adding the return the collector was run
directly on the shards and the scan was not repeated.  The JSON now
records the true elapsed time of 294 seconds, the screen horizon of 2
and the follow-up level of 3.  The three-state ternary universe joins
the 3-state binary, 2-state ternary and 4-state binary spaces as
exponential at the screened depth.

The class-poor program then moved past the five-million order cap with
a centralizer profile of the top group.  For `A wr B` the class number
is the Burnside sum over the classes of `B` of the centralizer average
of `c_A^n(c)`, where `n(c)` is the number of cycles of `c` on the
cycles of the class representative.  The profile depends only on `B`.
The 78 classes of `G2 = A4 wr A4`, order 248,832, were profiled in 3.2
seconds and reused for every base.  The formula agrees with GAP's own
class enumeration on C2 wr C2 (5), C3 wr C2 (9), A4 wr A4 (78) and A4
wr S3 (40), and the G2 profile reproduces the A4 tower class number
`k(G_3) = 3,105,414`.  The level-2 simple-base class numbers are 337
for A5 wr A5 at order 4.67e10, 5,856 for PSL(2,7) wr PSL(2,7) at
6.35e17, 2,744 for A6 wr A6 at 7.84e17, 22,095 for A7 wr A7 at
1.63e27, 681,240 for A8 wr A8 at 5.50e38 and 13,380,040 for M11 wr
M11 at 6.09e46.  The class exponents are 0.2369, 0.2116, 0.1922,
0.1597, 0.1506 and 0.1523.

The level-3 products over G2 reach much larger orders.  The class
number is 32,080,370 for A5 wr G2 at order 7.02e33, 250,038,828 for
PSL(2,7) wr G2 at 1.00e41, 1,579,224,199 for A6 wr G2 at 1.98e46,
39,171,127,914 for A7 wr G2 at 6.58e59, 18,847,387,381,914 for A8 wr
G2 at 1.85e74 and 161,569,571,290 for M11 wr G2 at 5.96e67.  The class
exponents fall from 0.2865 for A4 to 0.1654 for M11, with a shallow
plateau at A7 (0.1771) and A8 (0.1787).  The exponents stay positive,
so the finite families still do not settle the subexponential
question for the infinite tower.  They do move the exact class data
from order 4.6e22 to order 1.85e74, and they show that the class-poor
simple bases suppress the exponent more than A4 does in the same
construction.

The growing-rank family was then solved exactly.  For a fixed finite
`A` with `c = c_A` classes, the class number of `A wr S_n` is the
number of `c`-coloured partitions of `n`, with generating function
`prod_l (1-x^l)^(-c)` and recurrence
`n p_c(n) = c sum_{k=1}^n sigma(k) p_c(n-k)`.  The Burnside profile of
`S_n` gives the formula: the centralizer permutes the parts of equal
length and the multisets of `c` colours on `m` parts are counted by
`C(c+m-1, m)`.  The formula matches GAP's own class enumeration on eleven small cases.
C2 wr C2 = 5, C3 wr C2 = 9, A4 wr A4 = 78, A4 wr S3 = 40, A4 wr S4 =
105, A4 wr S5 = 252, A5 wr S3 = 65, and C2 wr S_n for `n = 3..6`
gives 10, 20, 36 and 65.  The profile engine gives A5 wr S5 = 506,
PSL(2,7) wr S7 = 6,372 and A6 wr S6 = 4,522, each equal to the
corresponding coloured partition number.  `wreath_rank.py` computes
eight bases up to `n = 200` in 0.09 seconds.

The order is `|A|^n n!`, so the class exponent is
`log p_c(n) / (n log |A| + log n!)`.  Since `log p_c(n)` grows like
`pi sqrt(2 c n / 3)` and `log |G|` like `n log n`, the exponent is
`O(1/(sqrt(n) log n))` and tends to zero.  The computed curves are
monotone.  For A5 the exponent is 0.2966 at `n = 3`, 0.1845 at
`n = 10`, 0.0844 at `n = 50` and 0.0403 at `n = 200`, where the order
is `1e730`.  For M11 it is 0.136 at `n = 10` and 0.036 at `n = 200`.
The thresholds for A5 are `n = 9` below 0.2, `n = 36` below 0.1 and
`n = 135` below 0.05.  The growing-rank family is not a self-similar
level tower, so it does not by itself produce a subexponential
self-similar group.  It does give the clean mechanism `k =
|G|^{o(1)}` with a fixed class-poor base, and it identifies the next
construction target: a self-similar group whose level quotients
contain these growing-rank wreath products as sections.

The wreath families are stored in `wreath_class.json` and
`wreath_rank.json` rather than in `atlas.sqlite`.  The cloud and
extension sites need the centralizer spectra and the level abelian
data, which are not available at these orders, and the same-tree-degree
rule would mark every pair involving these finite groups undecidable.

The 43 three-state ternary representatives were then enriched with
GAP at levels 1 to 3, including the orbital rank and the Gibbs
barcode, with eight niced workers.  The run took 24 seconds, all 43
jobs exited zero, and it wrote 129 level rows and 126 site rows.  The
level data matches the C screen on all 108 comparable order and class
rows with 0 mismatches.  The enriched source `automata3t` was ingested
in the full database build.  The database now has 604 presentations
with all five sites populated, 12390 site-level rows, 182106 pairs,
910530 site comparisons and 0 candidates.  The construction relation
layer has 310 relations, 242 site classes and 294 symmetry classes.
The Gibbs site now has 284 full witnesses over 133 presentations,
against 250 over 106 before the ternary ingest.  The extension site
keeps its two witnesses and the strict all-five view remains empty.
The 1806 pairs between the ternary tree and the binary tree are marked
undecidable, while the 1462 pairs between the two ternary sources are
compared.  The build takes 2.3 seconds and the file is 11.7 MB.

The A5-iterated tower was then reached at level 3 with a new
centralizer-class profile.  Instead of enumerating the centralizer of
each class of the level-2 group, the engine sums over the conjugacy
classes of the centralizer, weighted by class size, with the number of
cycles each representative induces on the cycles of the class
representative.  The profile depends only on the top group, so one
scan evaluates every base.  It reproduces the A4 tower validation
`k(G_3) = 3,105,414`.  The A5 tower has `k = 72,523,097,253` at order
`60^31 = 1.3264e55` and the exponents 0.3931, 0.2369 and 0.1970 at
levels 1 to 3, against 0.5579, 0.3507 and 0.2865 for A4.  The mixed
products over the A5 level-2 group give A4 0.2484 at order 4.4508e37,
PSL(2,7) 0.1833 at 2.0028e66 and A6 0.1783 at 3.7711e74.  The profile
took 365 seconds and 143 MB.  The A5 exponent is lower at every level
and still falling at level 3, but the limit remains open.

The simple-group wreath census profiled 18 tops in 36 seconds and
evaluated 180 base-top pairs exactly.  The five small validations pass.
The record is `A10 wr A10` at order `7.0156e68` with 341,341,920
classes and alpha 0.1239, followed by `M12 wr A10` at 0.1261,
`A10 wr A9` at 0.1283, `A9 wr A10` at 0.1295, `M12 wr A9` at 0.1307
and `M11 wr A10` at 0.1309.  The self-wreath exponent falls with the
alternating rank: A4 0.3507, A5 0.2369, A6 0.1922, A7 0.1597, A8
0.1506, A9 0.1342, A10 0.1239.  M11 is 0.1523, M12 0.1414 and
PSL(2,7) 0.2116.  The Matthieu tops are heavier, with the best M23
pair at 0.1639 and order 1e151 and the best M24 pair at 0.1531 and
order 1e102.  The census is the finite-group shadow of the growing-rank
effect and gives a target for a self-similar realization.

The third new family was the 2-state 4-letter universe.  The first
attempt at levels 1 to 3 stalled on the first level-3 batch because
the 4-ary level groups act on 64 points.  The screen was restarted at
levels 1 and 2 with an order cap of 100,000.  It covered all 147,456
automata in 436 seconds with six threads and produced 117 unique
fingerprints and 0 candidates.  The lowest two-level class rate is
0.223 over the class `a2t4_826bf27d8f`, a class of 1,632 automata.
The exact depth check refutes it: the level groups have order
`2^(n+1)` and class numbers 4, 5, 7, 11, 19, 35 and 67 at levels 1 to
7, so `k_n = 3 + 2^(n-1)` and the class exponent tends to 1.  The low
two-level rate was a small-order transient, and the class rate per
level approaches log 2.  The C core stops at level 7 because level 8
acts on 65,536 points and the point encoding is 16-bit.  The 4-ary
family is exponential at the measured depth.

The A6 tower was then completed at level 3 by a general sigma-orbit
cycle-index formula.  For `g = (a; sigma)`, the cycles of `sigma`
replace the blocks and the products `P_C` of the `a`'s around each
cycle replace the `a_i`.  The centralizer is an extension of
`prod C(P_C)` by the stabilizer `T` of the `P_C` conjugacy decoration,
and the Burnside average factorizes over the `tau`-orbits of
`sigma`-cycles.  The formula reduces to the base-element formula when
`sigma = id`, and it was validated against all 267 cached GAP rows at
the first full run and 282 at the timed rerun, with 0 mismatches in
both.  It then computed all 2,744 classes in one Python pass, and the
full pass takes 11 seconds and 17 MB.  The A6 tower has
`k = 1,185,821,062,914,350,688` at order `360^43 = 8.3370e109` and the
exponents 0.3306, 0.1922 and 0.1644 at levels 1 to 3.  The mixed
products over the A6 level-2 group give A4 0.2232, A5 0.1798,
PSL(2,7) 0.1684, A6 0.1644, A7 0.1479, A8 0.1497, M11 0.1386 and
M12 0.1356.  The pure tower level-3 sequence is A4 0.2865, A5 0.1970,
A6 0.1644.  The pipeline is reproducible with `./run_a6_tower.sh`,
which regenerates the class representatives only if missing and
reruns the formula.  `a6_formula_full.json` and `a6_formula_full.tsv`
hold the per-class values, and the GAP scripts and shards remain
independent cross-checks.

The A7 tower was then completed at level 3.  The 22,095 class
representatives of `A7 wr A7` were generated combinatorially: the
cycles of `sigma` are decorated by the 9 A7 classes, the decorations
are encoded in base 9, and the orbits under the centralizer image are
enumerated with a bitset.  The count matches `k(A7 wr A7) = 22,095`.
The general sigma-orbit formula evaluated all classes, and the
`cB = 1` normalization returned exactly 22,095.  The A7 tower has
`k = 1,020,135,896,696,093,192,851,031,685` at order
`2520^57 = 7.5828e193` and the exponents 0.2805, 0.1597 and 0.1393 at
levels 1 to 3.  The pure level-3 sequence is now A4 0.2865, A5 0.1970,
A6 0.1644, A7 0.1393, with successive drops 0.0642, 0.0399, 0.0326
and 0.0251.  The mixed products over the A7 level-2 group give A4
0.2064, A5 0.1679, PSL(2,7) 0.1577, A6 0.1543, A8 0.1413, M11 0.1307
and M12 0.1282.  The reproducible pipeline is `run_a7_tower.sh`; the
representatives are cached in `a7_parallel/a7_classes.tsv` and the
profile in `a7_formula_full.json` and `a7_formula_full.tsv`.  With the
cache, the formula rerun takes 3.15 seconds and 48 MB.

The A7 tower was then taken to level 4 by a double-wreath reduction.
The identity `k(A wr (A wr B)) = sum over classes h of B of
Z(C_B(h); S)`, with `S = sum over classes c of A of M_A(c) = k(A wr A)`,
was validated on the C2 tower, where the level-4 group has order 32768
and both sides give 230.  For A7, `S = k(G_2) = 22,095`, and the sum
over the 22,095 classes of `G_2` gives
`k(G_4) = 456252931825428457252573999068139464743030848406648545937658739416784192150805654848564974122331999549804147364198631937137592915484670911186431336576860294380750241186869044664657067130`
at order `2520^400 = 1e1360.56`, with alpha4 = 0.13646.  The A7 tower
exponents are 0.2805, 0.1597, 0.1393 and 0.1365, with successive drops
0.1208, 0.0204 and 0.0028.  The near plateau points to a positive
limit, not subexponential growth.  The pipeline is `run_a7_level4.sh`;
`a7_level4.py` and `a7_level4.json` hold the computation and the exact
result, and the timed rerun takes 2.36 seconds and 34 MB.

The full level-4 row was then computed for A4, A5, A6 and A7 with the
same reduction.  For every base the level-3 class number was recomputed
from the same `G_2` data and matched the known value exactly: A4
3,105,414, A5 72,523,097,253, A6 1,185,821,062,914,350,688 and A7
1,020,135,896,696,093,192,851,031,685.  The identity `S = k(A wr A)` was
verified against the level-2 class numbers 78, 337, 2744 and 22,095.
The level-4 class numbers are saved exactly in `level4_row.json`; the
exponents are 0.27133, 0.18935, 0.15993 and 0.13646 at orders `12^85`,
`60^156`, `360^259` and `2520^400`.  The level-3-to-4 drops are 0.0152,
0.0076, 0.0045 and 0.0028, shrinking with `n`, so the finite towers
point to a positive limit rather than subexponential growth.  The A7
generic run also reproduced the independent `a7_level4.py` result
exactly.  The pipeline is `run_level4_row.sh`; `level4_row.py`,
`level4_row.json` and the A4/A5 `G_2` dumps are cached, and the timed
rerun takes 4.86 seconds and 36 MB.

The five-site layer was then reframed around its refinement hierarchy.
The pair table shows that level_growth is a shadow of cloud: there are
95,210 growth-separating pairs and 0 where cloud agrees, because the
centralizer spectrum determines both the order and the class number.
Orbital is a shadow of extension or Gibbs: 83,777 orbital-separating
pairs and 0 where both extension and Gibbs agree.  Cloud, extension and
Gibbs are pairwise independent.  The independent-triple witnesses are
cloud 6,002 pairs over 222 presentations, extension 1 pair
(`tw_8_2`/`tw_8_3`) over 2 presentations, and Gibbs 149 pairs over 136
presentations.  The witness presentation sets are disjoint: no
presentation has two independent witnesses, so the strict all-three
view is empty, and the strict all-five view is empty for the additional
reason that level_growth and orbital cannot be unique separators while
their refiners are populated.  The database now has the tables
`site_refinement` and `site_necessity_independent` and the views
`v_site_refinement`, `v_independent_site_witness`,
`v_independent_site_coverage` and `v_all_independent_sites_necessary`.
The rebuild takes 3.07 seconds and the file is 11.8 MB.

The growing-rank census then tested whether the mechanism is realized
by the small automata.  For each of the 144 representatives of the four
exhaustive small universes (42 three-state binary, 34 two-state
ternary, 43 three-state ternary and 25 four-state binary) the exact
level groups were computed with FR's `ActivityPerm`, and their
composition factors were read from GAP's `CompositionSeries` at an
order cap of `1e16`.  The 529 level groups run to level 4, except four
two-state ternary representatives and the three-state ternary universe,
which stop at level 3.  All fit under the cap, the largest with order
7,412,080,755,407,364.  Every factor has order 2 or
3: 1,458 factors of order 2 and 759 of order 3 over 514 nontrivial
groups, with 15 trivial level groups.  No nonabelian simple factor
occurs, so no level group has an `A_k` section with `k >= 5` and the
maximum alternating degree is 0 in every row.  The deep towers give
the constant controls, `A5` at degree 5, `A6` at 6 and `A7` at 7,
fixed at every level, while the `A4` tower is solvable.  The census is
negative at the computed depth, so the growing-rank mechanism is not
realized by any of the screened automata.  The computation takes 82
seconds with 8 niced GAP workers; `growing_rank_census.py` writes
`growing_rank_census.json` and `growing_rank_census.tsv`.

The Aleshin automaton was then tested as the natural free candidate
outside the screened set.  It is the 3-state binary automaton
generating `F3` (Vorobets and Vorobets, 2007), with transition table
`[[3,2],[2,3],[1,1]]` and outputs `[(1,2),(1,2),()]`.  Its level
groups at levels 1 to 8 are all 2-groups, with orders 2, 4, 16, 128,
1024, 16384, 2097152 and 17179869184, and every one is solvable.  The
test takes about 1.4 seconds and is saved in `aleshin/`.

The negative is in fact a structural theorem.  A level group of a
self-similar group on the rooted `m`-ary tree is a subgroup of the
`n`-fold wreath product of `S_m`.  A subgroup of a wreath product has
composition factors of subgroups of the factors, and a subgroup of a
direct product has factors of subgroups of the factors.  Hence every
composition factor of a level group is a factor of a subgroup of
`S_m`, and an alternating factor `A_k` satisfies `k <= m`.  For
`m <= 4` every level group is solvable.  The growing-rank wreath
`A wr S_n` has an `A_n` factor, so it cannot be a section of an
`m`-ary level group once `n > m`, and no fixed-alphabet self-similar
group can realize the `k = |G|^{o(1)}` mechanism through growing
alternating factors.  The census's factors of order 2 and 3 are the
factors of `S_2` and `S_3`.  The A5, A6 and A7 towers attain the bound
at degrees 5, 6 and 7, and the A4 tower is the solvable `m = 4` case.
The proof and the consequences are in `fixed_alphabet_barrier.md`.

The escape is to grow the alphabet with the level.  A spherically
homogeneous tree with root degree `n` and a fixed binary group `A`
below has level-2 quotient `A wr S_n`, with `k = p_{c_A}(n)` and
`alpha = O(1/(sqrt(n) log n))` tending to zero.  The level-1 quotient
is `S_n`, with `k = p(n)`.  Deeper levels are the iterated `A`-wreath
over `S_n`.  A single-group version uses level degrees `m_d` tending
to infinity.  This is the growing-root family, a family of automata
with `n` root letters and a fixed binary automaton below.  It is the
only place the growing-rank mechanism can live.

The growing-root family was then computed.  The choice `m_1 = 2` and
`m_d = k_{d-1}` gives `W_d = W_{d-1} wr S_{m_d}`, with
`k_d = p_{k_{d-1}}(m_d)` and `|W_d| = |W_{d-1}|^{m_d} m_d!`.  The
exact levels 1 to 4 are 2, 5, 506 and `p_506(506)`, the last with 367
digits.  The saddle point of the coloured partition generating
function gives `log p_c(c) = kappa c + o(c)` with `kappa = 1.6776014`,
and the exact ratio at `c = 506` is 1.6688457.  The alpha sequence is
1, 0.773976, 0.410053, 0.0817292, 1.50113e-4, 10^-370.56 and
10^{-10^366.60}, so alpha tends to zero.  The exact level-4 value and
the saddle data are saved in `growing_root_family.json`.  The next
exact value `p_{k_4}(k_4)` is beyond exact enumeration, so the higher
levels use the saved asymptotic instead.  The computation takes 0.08
seconds and 11 MB.

The level-2 and level-3 quotients were then realized by explicit
level-dependent automata: the root `n`-cycle, the root transposition,
and the local lift of the block group into the first block.  With
`A = C2, A4` and `A5` the GAP check passes every order test `|B|^n
n!`, and the five class numbers that are cheap to compute match
`p_{c_B}(n)`: C2 at `n = 3, 4, 5` gives 10, 20 and 36, A4 at `n = 3`
gives 40, and `(C2 wr C2) wr S_3` gives 65.  The predicted values for
the larger groups are 105, 65, 190, 88,322 and 6,549,595.  The
verification takes about 1.2 seconds and 143 MB.  The pipeline is
`run_growing_root.sh`.  The family tables and the automata check are
in `growing_root_family.json` and `growing_root_automata.json`.

The decay was then validated in three ways.  The exact level-2 table
for `A = C2, A4` and `A5`, using `k(A wr S_n) = p_{c_A}(n)`, gives
alpha 0.042343, 0.044555 and 0.040250 at `n = 200`, with all three
sequences decreasing from `n = 5`.  The saddle constant was checked by
exact `p_c(c)` up to `c = 2000`: `log p_c(c)/c` is 1.6413896 at
`c = 100`, 1.6688457 at `c = 506` and 1.6750427 at `c = 2000`,
against `kappa = 1.6776014`, with the gap roughly halving as `c`
doubles.  The level-4 binary automata, with block group `C2 wr C2 wr
C2` of order 128, pass the order checks at 12,582,912 and
6,442,450,944, with predicted class numbers 1,960 and 13,685.  The
validation takes 0.61 seconds and 12 MB.  The files are
`growing_root_validation.py`, `.json` and `.tsv`.

The full growing-root family was then ruled out as finitely
generated.  Its level groups `W_d` have `W_d^ab = C2^d`, since each
`S_{m_d}` contributes a `C2`, so `W_d` needs at least `d` generators
and the inverse limit has abelianization `C2^N`.  GAP gives
`W_2^ab = [2,2]` and `W_3^ab = [2,2,2]`.  No finitely generated group
can have all `W_d` as quotients.

The survivor puts the growing alternating group in the base:
`G_1 = A_5` and `G_d = A_{m_d} wr G_{d-1}` with `m_d` tending to
infinity.  Since `A_{m_d}` is perfect, `G_d^ab = 0` at every level.
With `N_{d-1}` the degree of `G_{d-1}`, the class number satisfies
`p(m_d)^{N_{d-1}}/|G_{d-1}| <= k(G_d) <= p(m_d)^{N_{d-1}}
k(G_{d-1})`, so `alpha_d ~ log p(m_d)/log|A_{m_d}|` tends to zero
when `m_d >= N_{d-1}`.  The level-2 census gives the decreasing
sequence 0.236916, 0.207104, 0.181478, 0.178992, 0.165360 and
0.157510 for A5 to A10 wr A5.

The two-generator recursion is `x_d = (a_d,1,...,1)x_{d-1}` and
`y_d = (b_d,...,b_d)y_{d-1}`.  The projections are compatible, the
sections at block 1 generate `A_{m_d}`, and the top `G_{d-1}` is
transitive, so `G_d = <x_d,y_d>`.  The inverse limit contains the two
compatible sequences, and `G = <x,y>` is a two-generated
level-transitive group of automorphisms of the spherically
homogeneous tree with level quotients `G_d`.  GAP verifies
two-generation for `A6 wr A5`, `A7 wr A5`, the A5-tower level 3 of
order `60^31`, and `A7 wr (A6 wr A5)` of order `3.9965e116`, and the
explicit level-2 pair generates `A6 wr A5`.  The construction and
proof are in `growing_alternating_base.md`.

The infinite-group question was then tested.  The infinite orbit of
the zero vertex was computed directly in the inverse limit for
`m_d = d+4`, with level `D = 50` and radius 40.  The ball at radius
20 has 44,191 vertices, at radius 30 has 340,199, and at radius 40
has 2,072,450.  The ratio `B(R)/B(R-1)` stays between 1.198 and 1.201
from `R = 35` to `39`, so the orbit growth is exponential and the
word growth of `G` is exponential.  The easy bound conjugacy growth
`<=` word growth therefore gives nothing, and subexponential
conjugacy growth of the infinite group needs a direct class bound.
The computation takes 111 seconds and 1.0 GB.  The files are
`infinite_group_growth.py`, `.json`, `.tsv` and the logs.

The infinite-group target was then switched to the Grigorchuk group.
The standard Grigorchuk group (`grig012`,
`GrigorchukGroups([1,2,3])`) has intermediate conjugacy growth, with
`(1/n) exp(n^0.5) < f(n) < (1/n) exp(n^0.767)` up to constants, so
`f(n) = exp(o(n))` (arXiv:1409.8222).  The quotient is not
subexponential: the level class numbers 2, 5, 20, 61, 619 and 61,216
at orders 2, 8, 128, 4096, `2^22` and `2^42` give
`k(G_n)/|G_n|^{1/3}` near 3.8, and the cube-root conjecture would give
exponent 1/3.  So the Grigorchuk group meets the infinite-group
criterion but not the level-quotient one.  The five-site data for
`grig012` is complete at levels 1 to 5 in `atlas.sqlite`.  The
construction is recorded in `grigorchuk_infinite_growth.md`.

The Grigorchuk-alternating hybrid was then tested for both properties
at once.  The finite level group is `G_d = A_{m_d} wr Gamma_{d-1}`,
with `m_d=d+4` and the Grigorchuk top; the generators are the four
lifted Grigorchuk generators and the two local alternating generators.
The orbit growth is polynomial: at `d=18` the ball at radius 120 is
7,249 with ratio 1.009, and the ball grows by about 660 vertices per
10 steps after radius 50.  But the full wreath product has an
independent lamplighter base: the number of base configurations grows
like `(m!)^B(R)` with `B(R)` polynomial, which is exponential in `R`.
The hybrid therefore fails the infinite-group criterion.  The both
construction remains open; the alternating action has to be tied to the
self-similar structure.  The files are `hybrid_orbit_growth.py`,
`.json`, `.tsv` and the note `hybrid_both.md`.

The full hybrid's lamplighter was then removed by a diagonal tying.
The level group is `G_d = A_{m_d} x Gamma_{d-1}` with `m_d = 2^d` and
the alternating group acting by the same element in every Grigorchuk
block.  The base is a single diagonal copy, not the independent
`A_{m_d}^N`, so there are no independent lamps.  The orbit growth is
polynomial: at `d=11` the ball at radius 100 is 20,201 with ratio
1.020.  The quotient exponent decreases from 0.72453 at `d=2` to
0.39200, 0.24226, 0.14735, 0.09466 and 0.06329 at `d=7`.  This is the
first construction with both numerical signatures: quotient decay and
subexponential orbit growth.  The remaining open point is a proof that
the inverse-limit word growth is subexponential.  The files are
`diagonal_tied_growth.py`, `.json`, `.tsv` and the note
`hybrid_both.md`.

The direct-product diagonal model failed the nesting test: the
projection of `A_{m_d} x Gamma_{d-1}` has image `Gamma_{d-2}`, not the
previous level group, and repairing it with all previous alternating
factors gives an infinite product that is not finitely generated.  The
valid finitely generated version is the diagonal product
`G = <x,y> <= prod A_{2^i}`, with `x=(a_i)`, `y=(b_i)` and level
quotients the full products `G_d = prod_{i<=d} A_{2^i}`.  The factors
are pairwise non-isomorphic simple groups, so Goursat gives the full
product; the projections drop the last factor; the group is
two-generated.  The quotient exponent falls from 0.648 at `d=2` to
0.0676 at `d=7`.  A word search over reduced words of length 12 found
708,588 words and 954 kernel words.  Since `x^3=1` in every quotient,
550 of the kernel words are consequences of `x^3=1` in `C_3*Z`, and
404 are not.  The first extra relation is
`x^5 y x y^-1 x^-1 y x y^-1`.  So the group is a proper quotient of
`C_3*Z`, not free.  The diameter of the level-d product gives a
subexponential lower bound on the word growth; the upper bound is
open.  The files are `diagonal_product_words.py`, `.json`, `.tsv` and
the note `diagonal_product.md`.

The first extra relation was then evaluated at higher levels.  With
`x^3=1`, the word is `(x^-1 y x y^-1)^2`, and it is the identity in
`A_m` for m=4,8,...,1024 with zero moved points.  So the group
satisfies the law `(x^-1 y x y^-1)^2=1`, a genuine relation of the
class.  The law is the first concrete handle on the variety.  The
upper bound on the word growth remains open; the next step is to
analyze the variety defined by `x^3=1` and this law, or to extend the
word search.  The files are `diagonal_product_law.py`, `.json` and
`.tsv`.

The A4/A5 chain check was then run.  In `A_m` with `a=(1,2,3)` and
`b=(2,...,m)`, `<a, b a b^-1>` has order 12 and
`<a, b a b^-1, b^2 a b^-2>` has order 60 for m=8,16,32.  Consecutive
conjugates generate `A_4`, then `A_5`.  The limit subgroup
`H = <y^k x y^-k>` is the stable alternating group `A_infinity`, and
`y` acts by the shift, so the candidate has the structure
`A_infinity x| Z`, a lamplighter-type extension.  The upper bound
attempt: a conjugate `y^k x y^-k` has word length `2|k|+1`; a word of
length R has positions bounded by R, and the naive support count gives
`exp(O(R log R))`, not subexponential.

The upper bound is in fact false.  The group contains the
finite-base lamplighter `C_2 wr Z`.  Take the double transposition
`d_0 = (p_0 q_0)(p_1 q_1)` in `A_infinity`, and let
`d_k = y^(2k) d_0 y^(-2k)`.  The supports are disjoint, so the `d_k`
are commuting involutions, and `y^2` conjugates `d_k` to `d_(k+1)`.
Hence `<d_0, y^2> = C_2 wr Z`.  The lamplighter has exponential word
growth, and the embedding has finite distortion, so `G` has
exponential word growth.  The diagonal product fails the
infinite-group criterion; the both construction remains open.  The
files are `diagonal_product_chain.g` and its log.

The alternating-top family was then tested.  Let `G_d = G_{d-1} wr
A_{m_d}` with `G_1 = A_5`.  Every level group is perfect, so the
abelianization obstruction is gone.  The class-poor census gives the
decreasing exponents 0.236916, 0.217827, 0.203672, 0.192503, 0.183145,
0.175115 for `A_5`, ..., `A_10` wr `A_5`.  But the lamplighter
survives at level two: in `A_5 wr A_6` the base double transposition
`(1,2)(3,4)` in the first block and the top 5-cycle `(1,2,3,4,5)`
generate a subgroup of order 160 with structure
`C2 x ((C2 x C2 x C2 x C2) : C5)`, the finite lamplighter `C_2 wr
C_5`.  Shifting the base block through the top cycles gives disjoint
supports, so the infinite family is expected to have exponential word
growth.  The alternating top fixes the abelianization but not the
lamplighter.  The next construction is imprimitive: a top preserving
a block system, so disjoint supports are never conjugated across
blocks.  The files are `alternating_top_check.g` and the note
`alternating_top.md`.

The imprimitive fallback was then tested.  Let
`G_d = (G_{d-1} wr A_{b_d})^2`, so the top `A_{b_d} x A_{b_d}` fixes
two orbits of `b_d` base blocks and a base element is never conjugated
across the two orbits.  The level-2 group `(A_5 wr A_5)^2` is
two-generated, with a random pair reaching the full order `60^12`.
The class number of `G wr A_5` is the exact polynomial

    P_5(k) = (k^5 + 35 k^3 + 24 k)/60 + (k^3 + k^2)/2 + k^3 + 2k,

and `P_5(5) = 337`, matching the census.  With `b_d = 5` the exponent
converges to 0.214426 and the lamplighter is bounded by `C_2 wr C_5`.
With `b_d = d + 4` it converges to 0.19403.  With the degree choice
`b_d = N_{d-1}` it converges to 0.165046 while the lamplighter sizes
`5, 49, 4999, 49,999,999, ...` explode.  The recurrence

    alpha_d = (alpha_{d-1} - r_d)/(1 + r_d),
    r_d = log|A_{b_d}| / (b_d log|G_{d-1}|),

shows that `alpha_d -> 0` requires `b_d` to grow roughly like
`exp(c_d log|G_{d-1}|)` with non-summable `c_d`, which makes the finite
lamplighter unbounded.  The imprimitive block-diagonal top therefore
cannot be the both construction.  The files are
`imprimitive_stall.py`, its JSON and TSV, the generation check
`imprimitive_generation_check.g`, and the note
`imprimitive_barrier.md`.

The block-preserving generator search then produced a live candidate.
Random pairs with `x` a product of disjoint 3-cycles on a triple
system and `y` a product of disjoint transpositions on a pair system
generate `A_m` at m=24, 48, 96 and 192, with orders equal to `|A_m|`
in GAP.  The imprimitive diagonal product uses `m_i = 24 * 2^i`.  The
level groups are full products of `A_{m_i}` by Goursat, so the quotient
exponent is 0.136103, 0.099252, 0.070253, 0.048686, 0.033256,
0.022498, 0.015126, 0.010130 and tends to zero.  The word search up to
length 12 finds the fixed shift word `(xy)^4 x`, with maximum cycle
lengths 17, 32, 57, 130 and orders 51, 32, 456, 24180, so the group is
infinite.  The short-base lamplighter search tests the thirteen
involutions among normal forms up to length 12 (`y`, `xyX`, `Xyx`,
`yXyxy`, `yxyXy`, and eight length-9 or length-11 forms, all of full
support).  None has ten pairwise commuting conjugates by the shift in
every factor.  The obvious lamplighter is absent at this depth, and
the infinite-group criterion remains open.  The files are
`imprimitive_diagonal_product.py`, `imprimitive_diagonal_generators.json`,
`imprimitive_diagonal_words.json` and `.tsv`,
`imprimitive_diagonal_product_check.g`,
`imprimitive_diagonal_lamplighter.py`, and the note
`imprimitive_diagonal_product.md`.

The direct word-growth bound was then run.  The reduced words of
`C_3 * C_2` were evaluated in `A_24 x A_48`.  At R=30 the free ball has
31,565 words and the pair separates all of them, at R=40 it has
525,449, and at R=50 it has 8,745,210.  There are no kernel words in
the pair up to length 50.  The ball in `G` of radius 50 therefore has
at least 8,745,210 elements.  The ratio over each block of five
lengths is 4.08, which gives the plastic constant 1.3247.  The word
growth is exponential over the computed range.  The random
construction suggests the group is almost surely the free product
`C_3 * C_2`, which has exponential word and conjugacy growth.  The
word-growth route therefore does not support the candidate.  The files
are `imprimitive_diagonal_ball.py`, its JSON and TSV, the length-50
copies, and the logs.

The next construction was then tested: the `A_5`-fibered
growing-alternating-base family.  Let `G_1 = A_5` and
`G_d = G_{d-1} x_{A_5} (A_{m_d} wr A_5)`, the fiber product over the
fixed `A_5` quotient.  The kernel of `G_d -> G_{d-1}` is `A_{m_d}^5`,
not `A_{m_d}^{N_{d-1}}`, so the finite lamplighter is bounded by
`C_2 wr C_5`.  The class-number upper bound with `m_d = d + 4` is
0.207104, 0.203520, 0.199571, 0.191944, 0.184738, and the weighted
average tends to zero.  The level-3 fiber product is two-generated:
with `G_2 = A_6 wr A_5` and `G_3 = A_7 wr A_5`, the matched diagonal
generators produce the full fiber product of order
`36869432941283062579200000000000 = |G_2||G_3|/60`.  The group acts on
the spherically homogeneous tree with level degrees `5, m_d, 5,
m_{d-1}, ...`, and the fibered recursion is explicit.  The next tests
are the orbit growth and a direct conjugacy-growth bound.  The note is
`fiber_product_family.md` and the check is `fiber_product_check.g`.

The orbit growth was then computed.  The zero-vertex orbit in the
finite-level tree saturates at 7,875 vertices for four stages, 86,625
for five stages, and 1,126,125 for six stages, at radii 18, 25 and 33.
The orbit size multiplies by exactly the new base degree at each stage,
and the saturation rate `log(orbit)/R` decreases from 0.498 to 0.455 to
0.422.  The orbit is finite at every stage because the tree is finite,
so the orbit diagnostic alone is not a word-growth bound.  The files
are `fiber_product_orbit.py`, its JSON and TSV, the stage-4, stage-5
and stage-6 copies, and the logs.

The direct word-growth bound was then run.  The level-3 fiber product
is generated by the pairs `(x_2, h_x)` and `(y_2, h_y)`, with
`G_2 = A_6 wr A_5` and `H_3 = A_7 wr A_5`.  The reduced words of
`C_3 * C_2` were evaluated in the pair.  At R=30 all 31,565 free
words are distinct, and at R=40 all 525,449 are distinct.  The ball of
radius 40 in the infinite group therefore has at least 525,449
elements, with the plastic-constant growth rate 1.3247.  The word
growth is exponential over the computed range.  The orbit saturation
was a finite-tree artifact, not evidence of subexponential growth.
The fiber product does not pass the word-growth route.  The files are
`fiber_product_ball.py`, its JSON and TSV, the length-30 and length-40
copies, and the logs.

The contraction construction was then tried.  Let `G_1 = A_5` and
`G_d = G_{d-1} wr A_{m_d}`, with self-similar generators

    x_t = (x_{t-1}, 1, ..., 1) alpha_t,
    y_t = (1, y_{t-1}, 1, ..., 1) beta_t.

The sections are the previous generators, so words split among the
branches.  The class exponent with linear `m_d = d + 4` is 0.217827,
0.174673, 0.168124, 0.167241, 0.167136, stalling at 0.1671.  With fast
`m_d = k_{d-1}` it is 0.236916, 0.0570701, 1.6022e-4, 4.737e-250,
decaying to zero.  The orbit with degrees 5, 11, 101, 1001 at depth 4
has 145,561 vertices at R=60, ratio 1.0399 and rate
`log(ball)/R = 0.198`, only 2.6 percent of the finite tree.  This is
below the fiber product rate 0.422 and the growing-base rate 0.363.
The contraction is visible, but the orbit is still growing at R=60, so
this is not yet a proof.  The next test is a direct word-growth bound
with the free model `C_3 * Z`.  The files are
`contracting_top_class.py`, `contracting_top_orbit.py`, their JSON and
TSV, and the note `contracting_top_family.md`.

The direct word-growth bound was then run.  The free model is
`C_3 * Z`, and the level-2 group is `A_5 wr A_7`.  At N=15 the free
ball has 531,097 normal forms, and the level-2 group has 501,605
distinct permutations, with 504,526 states in the BFS.  The group is
within 5.5 percent of the free ball.  The contraction is visible in the
orbit but not in the word ball: almost all free words remain distinct
in `G_2`.  The word-growth route is not supported over the computed
range.  The candidate is not proved subexponential.  The files are
`contracting_top_ball.py`, its JSON and TSV, and the log.

The split-section variant was then tested.  Let

    x = (x_1, y_1, 1, ..., 1) alpha,
    y = (y_1, x_1, 1, ..., 1) beta.

Both previous generators appear in the first two branches, so every
word splits between them.  At level 2, in `A_5 wr A_7`, the ball at
N=12 has 1,046,327 distinct permutations against a free-group ball of
1,062,881, a deficit of 1.6 percent.  The per-step ratio is 2.9866
against the free ratio 3.  The split sections also do not collapse the
word ball.  The contraction remains visible only in the orbit.  The
files are `contracting_split_ball.py`, its JSON and TSV, and the log.

Another contracting family was then proposed: the Grigorchuk-fibered
alternating family `G_d = Gamma_{d-1} x_{C_2} (A_{m_d} wr C_2)`, with
`m_d = |Gamma_{d-1}|`.  The top is the Grigorchuk group, which is
contracting, and the kernel is only `A_{m_d}^2`, so the lamplighter is
bounded by `C_2 wr C_2`.  The class exponent upper bound, from the exact
Grigorchuk level data and the Hardy-Ramanujan estimate, is 0.324092,
0.0469437, 0.00519049, 8.76592e-5, 4.35089e-8.  The level-3 check with
`Gamma_2 = D_8` and `H_3 = A_5 wr C_2` gives the full fiber product of
order `28,800 = 8 * 7,200 / 2`, so the two matched generators work.
The next test is the orbit growth of the fibered tree action.  The
files are `grigorchuk_fiber_class.py`, its JSON and TSV,
`grigorchuk_fiber_check.g`, and the note
`grigorchuk_fiber_family.md`.

The level-3 word ball was then computed.  The group is
`D_8 x_{C_2} (A_5 wr C_2)`, of order 28,800.  With the two matched
generators the ball matches the free group to N=3 (53), then falls to
6,600 against 13,121 at N=8, and saturates at 28,800 by N=14, while the
free ball at N=14 is 9,563,937.  The level-3 group is far from free,
unlike the alternating-top and fiber-product families.  The group is
small, so the level-4 orbit growth is the decisive next test.  The
files are `grigorchuk_fiber_ball.py`, its JSON and TSV, and the log.

The nesting check then showed that the pure-Gamma tower is not a valid
level system.  The projection kills the new base and lands in
`Gamma_{d-2}`, not in `G_{d-1}`.  The corrected tower is `G_1 = D_8`
and `G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2)`.  The group
`D_8 x_{C_2} (A_5 wr C_2)` of order 28,800 is level 2 of the corrected
tower, so its word ball remains the relevant level-2 check.  The class
exponent with `m_d = |G_{d-1}|` is 0.773976, 0.324092, 2.15185e-6 and
`exp(-6.796e10)`.  The next test is the level-3 orbit of the corrected
tower.  The files are `grigorchuk_fiber_recursive_class.py`, its JSON
and TSV, and the log.

The level-3 product orbit was then computed.  The corrected
`G_3 = G_2 x_{C_2} (A_5 wr C_2)` acts on the product of the `G_2` set
(40 points) and the `A_5 wr C_2` set (10 points), 400 points.  The four
matched generators give a zero-vertex orbit of 20 points, saturating at
R=4.  The product action is not the fibered tree action, so this is a
finite-level data point.  The recursive fibered tree action is the next
implementation.  The files are `grigorchuk_fiber_level3_orbit.py`, its
JSON, and the log.

The recursive fibered tree orbit was then computed.  Vertices are
`(i_d, j_d, i_{d-1}, j_{d-1}, ..., i_1, k_1)`, with the four fixed
Grigorchuk generators lifted through the tower.  With `m_t = 5`, the
zero-vertex orbit is 20 for three to six stages, and random-basepoint
orbits are 80, 100, 1,200 and 1,200, while the trees have 400, 4,000,
40,000 and 400,000 vertices.  The orbits saturate by R=12.  This is the
strongest confinement signal in the project.  The orbit size does not
grow monotonically with the stage count, so it is a diagnostic, not an
asymptotic proof.  The next step is a direct word or conjugacy growth
bound.  The files are `grigorchuk_tower_orbit.py`, the stage-3 to
stage-6 JSON and TSV copies, and the logs.

The level-2 contraction test was then run.  The group has order 28,800
and the section group 480.  For every element the maximum root-section
word length was computed.  It follows the word length up to R=7 and
then saturates at the section-group diameter 7, while elements reach
word length 12.  The simple halving inequality fails at level 2.  The
section group is finite and small, so this is not decisive for the
infinite tower, but the direct constant-factor contraction is not
supported.  The files are `grigorchuk_contraction_test.py`, its JSON
and TSV, and the log.

The level-3 ball was then computed on the 400-point tree.  The ball
sizes for R=1 to 11 are 9, 50, 218, 788, 2,398, 6,372, 13,984, 23,134,
27,472, 28,588 and 28,800, and it stays at 28,800.  The level-3 group
has order 103,680,000 and the free ball at R=11 is 354,293, so the
level-3 ball is 8.1 percent of free and saturates at the level-2 group
order.  The level-3 section computation is too heavy for the Python
approach; the ball itself is a strong confinement result.  The files
are `grigorchuk_contraction_test3.py`, its ball JSON, and the log.

The GAP generation check then exposed a decisive flaw.  The four fixed
generators A,B,C,D, acting on the 400-point level-3 tree, generate a
group of order 28,800, not the full level-3 group of order
103,680,000.  The index is 3,600, exactly `|A_5|^2`, the new kernel.
The four sequences generate a diagonal copy of `G_2` and miss the new
alternating base.  The section group has order 1,728,000.  The level-2
and level-3 balls and the recursive orbit computed earlier are
therefore for this diagonal subgroup, not the full fiber-product
tower.  The class exponent computed for the full `G_d` is not realized
by the four-generator group.  The four fixed generators do not generate
the full tower, but the six-generator theorem below shows that two
extra compatible base sequences suffice.  The files are
`grigorchuk_sections_to_gap.py`, `grigorchuk_level3_sections.g`, and
the logs.

The obstruction was then proved theoretically.  The four fixed lifts
are a graph of a homomorphism from `G_2` to `A_5 wr C_2`.  A graph
subgroup projects isomorphically to the previous level, so its
intersection with the new base `A_5^2` is trivial.  GAP verifies the
level-3 instance, with generated group order 28,800 and missing index
3,600.  The graph lemma applies at every level where the fixed
assignment extends to a homomorphism.

The six-generator test then disproved that repair.  GAP computes
`|<A,B,C,D,X,Y>| = 28,800` at level 3, the same as the four-generator
group, not the full 103,680,000.  The extra sequences `X_2=(a,h_3)`
and `Y_2=(c,h_3)` still form a graph.  The graph condition is about the
relations of `G_{d-1}`, not about the number of base components.
Adding elements whose components satisfy the same homomorphism leaves
the graph intact.  The six-generator theorem is false.  The general
non-finite-generation question remains open.  The class exponent
applies to the full level groups, but a finitely generated realization
of the full tower is missing.  The earlier four-generator balls and
orbits are for the diagonal subgroup.  The note is
`fiber_product_generation_barrier.md`.

The kernel generator then repaired the obstruction.  A compatible
sequence W whose new top section is a kernel element breaks the graph.
At level 3 the four lifts plus W generate the full group of order
103,680,000, not the graph of order 28,800.  GAP checks four kernel
choices (3-cycle in one block, 3-cycle in both, 3-cycle and inverse,
5-cycle) and all four give the full order.  The full group has 1,325
conjugacy classes, the graph has 65.  The exact exponents in the fixed
m=5 model are 0.4065 and 0.3895, so the fixed tower does not decay.
The growing tower with m_d=|G_{d-1}| has the class bound 0.773976,
0.324092, 2.15185e-6 and exp(-6.796e10), so the quotient criterion
holds.  The decay requires m_d log m_d to dominate the accumulated log
order, which ties it to super-exponential local degrees.  The five
compatible sequences generate the full tower at every level, so the
full tower is finitely generated and residually finite.  The infinite
conjugacy growth is open.  The files are
`grigorchuk_kernel_generator_to_gap.py`, `grigorchuk_kernel_level3.g`,
and `kernel_generator_tower.md`.

The five-generator level-3 ball was then censused.  The symmetric
closure of A,B,C,D,W0 acts on 400 points.  The ball sizes for R=1 to 8
are 11, 81, 463, 2,264, 10,112, 41,388, 156,224 and 300,000 (capped).
The numbers of distinct cycle types are 6, 17, 27, 41, 57, 84, 105 and
119.  The full level-3 group has 1,325 classes, so the cycle-type count
is a lower bound for the ball class count and the ball class count is
at most 1,325.  The type count grows far slower than the ball.  The
ball is far from free, since ten symmetric generators would give about
10^8 words at R=8.  The census is a diagnostic for the conjugacy depth
route, not a proof.  The files are `grigorchuk_five_ball_classes.py`
and its JSON.

The conjugacy growth route was then written down.  The level class
number is a lower bound for the ball class count, not an upper bound,
because the quotient map sends G-classes onto G_d-classes.  The upper
bound needs a conjugacy depth lemma: at a level d(R) the G_d-classes on
the ball must equal the profinite classes.  If the depth is at most a
doubly exponential function of R, the super-exponential decay of the
class exponent makes k(G_{d(R)}) subexponential.  The Osin
construction over the profinite completion would then give a finitely
generated group with the same level quotients and conjugacy classes
equal to the profinite classes.  The construction adds relations in
the residual, which are trivial in every G_d.  The local block A_m has
diameter 6, 10, 12, 17, 21 for m=5 to 9 with a 3-cycle and an m-cycle,
consistent with a quadratic diameter, so the blocks do not force
super-exponential word growth.  The note is `conjugacy_growth_route.md`.

The Bishop-Schesler wreath tower was then tested on the quotient side.
Its level groups are iterated wreath products with the top degree fixed
and the deeper degrees growing.  Using the exact Burnside profile for
degrees at most 10 and the leading identity term for larger degrees,
the class exponent decays.  With top degree 5 and fast deeper degrees
5, 10, 100, 1000, 10^4, 10^5, 10^6, 10^7 the exponents are 0.201112,
0.0482411, 0.011602, 0.00291605, 0.000750966, 0.000198106 and
5.34504e-05.  The linear sequence 5 to 10, 20, 100, 1000 gives 0.257137
down to 0.0116009.  The exponent decays even with a fixed top degree,
because the base is repeated and the deeper degrees grow.  The absolute
class number at the separation depth still grows.  At depth 2 to 4 of
the fast sequence the log class numbers are 8.08e9, 8.08e14 and
8.08e18, and at depth log R the level class number can exceed any
polynomial in R.  The H-norm contraction halves the number of
H-factors, not the word length of an H-factor, so it is not a word
growth recursion.  The construction is finitely generated and branch
and has a conjugacy-preserving Frattini embedding, but its infinite
growth is open.  The note is `bishop_schesler_tower.md`.

The infinite side was then proved for the Bishop-Schesler group with a
base of subexponential growth.  The proof is in
`infinite_side_theorem.md`.  The H-norm of an element of word length R
is at most C R, and Lemma 5.3 of Bishop-Schesler halves the H-norm of
each section.  The first-level sections are the recursive x-section,
the rooted y and z sections, and the identity.  The y and z sections
are images of G x A, and the rigid stabilizer of the x-vertex is a copy
of the shifted group, so it conjugates the x-section independently.
The class of an element is determined by the top and y, z data and by
the class of the x-section.  A word of length R has at most v_G(R)^3
choices for the top and y, z data at each level, where v_G is the word
growth of the base.  The recursion is

    F(n,R) <= C v_G(R)^3 F(ceil(n/2),R),

with base F(1,R) <= v_G(R)|A|.  Unrolling over log R levels gives

    F(R) <= exp(O(R^alpha log R)),

which is subexponential for alpha < 1.  The Grigorchuk base has
alpha = log 2 / log lambda, about 0.767.  The class exponent side is
proved by the normal series of the iterated wreath product.  The level
groups satisfy k(W_n) <= prod_i p(d_i)^{N_i}, and the weighted average
of the local exponents tends to zero because the deepest weight
dominates and d_i tends to infinity.  Hence k(W_n) = |W_n|^{o(1)}.
The Bishop-Schesler group with the Grigorchuk base is a finitely
generated branch group with both required properties.  (This claim was
later corrected: the H-norm base case fails, and the subexponential
conjugacy growth bound is not proved.  See the formal proof attempt
below.)

The Guba-Sapir target was then analyzed.  The construction is not
pro-p and not finitely presented, so it does not address
Jaikin-Zapirain or the finitely presented Guba-Sapir conjecture.  The
reasonable variant is the residually finite branch form.  The missing
lemma is exponential word growth.  A symbolic section search in the
one-level Bishop-Schesler recursion shows that the word HBH has two
recursive sections and HBHBH has three, so the single-spine obstruction
is false.  The ball sizes for words of length 1 to 8 are 4, 9, 20, 41,
84, 169, 340 and 681, with maximum H-sections 1, 1, 2, 2, 3, 3, 3 and
3.  A ping-pong pair is not yet found.  The status is in
`pingpong_status.md`.

The pair search was then run.  It finds 794 candidate pairs with
disjoint recursive supports and top-level separation in the symbolic
ball to length 7.  The first is u=H and v=HB, with H at vertex 0 for u
and H at vertex 2 for v.  The candidate is not a free witness.  Since
HB=H B, the pair (H,HB) generates the same subgroup as (H,B), the whole
symbolic group.  The finite conditions cannot distinguish a free pair
from a generating pair.  The exact ping-pong lemma needs boundary sets,
and on a finite level bijectivity forces the sets to be complementary,
so the finite search is degenerate.  The free-subgroup question remains
open.  The files are `pingpong_pair.py`, its JSON and TSV, and the
updated `pingpong_status.md`.

The free subgroup was then proved structurally.  The Bishop-Schesler
group contains the Neumann-Segal group of its alternating level groups.
Lemma 4.3 gives the first-level decomposition, and the rigid
stabilizers contain the rooted alternating groups.  The top groups
conjugate them to all vertices, so the iterated wreath product
`W_l = B_0 wr ... wr B_l` is a subgroup for every `l`.  The degrees
`|X_l| = |Q_l| + 5` are unbounded because the Grigorchuk quotients
grow.  The Neumann-Segal theorem (arXiv:1510.08830, Section 6) then
gives `F_2`.  Hence the word growth is exponential.  The free subgroup
proof is in `free_subgroup_theorem.md`.

The subexponential conjugacy growth bound was then checked formally.
The attempt is in `formal_conjugacy_growth_proof.md`.  The base case
fails.  The H-norm 1 elements are `b_1 h b_2` with `b_i` in the rooted
alternating group `B_l`.  The `B_l` action mixes the `A`-part of
`H = G x A`, so the `Gamma_l`-classes of these elements are not
controlled by H-classes.  The base count `F_l(1,R) <= v_G(R)|A|` is
false.  The H-norm recursion does not prove subexponential conjugacy
growth.  The group is not yet a counterexample to the residually finite
branch form of Guba-Sapir.  Its conjugacy growth remains open and may
be exponential, since it contains `F_2`.  The construction does not
give a finite presentation, so the finitely presented conjecture is not
addressed, and the group is non-amenable.

The finite-base case was then computed.  Take `G=1`, so `H=A=Alt(6)` and
`B_l=Alt(6)` at every level.  The group has exponential word growth by
the Neumann-Segal bounded-degree theorem.  The level-2 tree has 36
points.  The ball sizes for R=1 to 8 are 9, 53, 289, 1477, 7087, 32555,
144637 and 300000 (capped).  The numbers of distinct cycle types are 5,
11, 17, 28, 48, 73, 105 and 151.  The ball grows exponentially, while
the cycle-type count grows much more slowly.  This is a positive
diagnostic for subexponential conjugacy growth in the finite-base case,
but it is not a proof.  The cycle type is coarse, and the number of
cycle types can saturate while the class count grows.  The files are
`bishop_g1_ball_classes.py`, its JSON and TSV, and `bishop_g1_case.md`.

The level-3 census was then run.  The tree has 216 points.  The ball
sizes for R=1 to 7 are 9, 61, 397, 2489, 15211, 90859 and 300000
(capped).  The numbers of distinct cycle types are 5, 11, 21, 63, 169,
427 and 1013.  The type count grows with ratios about 2.2 to 3.0, much
faster than at level 2.  The level-2 slow growth was an artifact of the
coarse quotient.  The level-3 data are consistent with exponential
conjugacy growth, not subexponential.  The finite-base case is not a
promising counterexample.  The files are
`bishop_g1_level3_ball_classes.py`, its JSON and TSV, and the updated
`bishop_g1_case.md`.

The local alternating block was then computed directly.  The ball sizes
of A_m with a 3-cycle and an m-cycle grow exponentially, with ratios
about 2.1 in the middle of the range.  The diameters for m=5 to 9 are
7, 11, 13, 18 and 19, roughly linear, not quadratic.  The earlier
quadratic fit was wrong.  The top block at depth d is reached with O(d)
letters, so the fiber tower has exponential word growth.  The
subexponential word-growth route for the fiber tower is dead.  The
files are `alt_block_growth.py`, its JSON and TSV, and
`alt_block_growth.md`.

The construction inventory was then written to
`construction_inventory.md`.  It records the five-generator fiber
tower, the Bishop-Schesler group with the Grigorchuk base, the
Bishop-Schesler wreath class exponent, and the local block growth
correction, together with the killed constructions and what each
surviving object is meaningful for.
