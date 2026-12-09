# GGS groups and the level-4 test

The GGS groups on the p-ary tree are self-similar groups with infinite
coclass. They are defined by a fixed odometer generator and a second
generator whose sections are chosen from a short list. The scan in
`ggs_scan.csv` covers p=3 and p=5.

## The p=3 groups

```
type               orders                    classes          eta3
Fabrykowski-Gupta  3, 81, 59049, 3^29        3, 17, 169       0.348
Gupta-Sidki        3, 81, 19683, 3^23        3, 17, 99        0.321
```

The Gupta-Sidki type has the smallest per-level exponent found in the
self-similar screens, `eta3 = 0.3208`, below `1/3`.

The standard Gupta-Sidki automaton is

    a = (1,1,1) sigma,    b = (a,a,b),

with sigma the 3-cycle. The FR machine is

    FRMachine(["a","b"], [[[],[],[]],[[1],[1],[2]]], [(1,2,3),()]).

The level-4 quotient was computed with `NrConjugacyClasses`:

```
level 3: order 3^9  = 19683,        classes 99
level 4: order 3^23 = 94143178827,  classes 14475
```

The per-level exponent is

    eta4 = log(14475/99) / log(3^14) = 0.3241,

essentially the same as `eta3 = 0.3208`. The global density at level 4
is `log_3(14475)/23 = 0.379`.

The Gupta-Sidki group therefore beats the cube-root exponent per level
but the exponent is stable, not decaying. It is exponential with
density about `0.32`, not subexponential. It is a counterexample to a
universal `1/3` law for non-binary branch groups, and a new quantitative
data point for the class-growth question.

## The full 27-machine scan

All 27 machines with the odometer `a=(1,1,1)sigma` and the sections of
`b` in `{identity, a, b}` were scanned through level 3. The output is in
`gs3_scan27.out`.

```
best eta3:  0.32075, attained by 6 machines (Gupta-Sidki variants)
next:       0.34842, attained by the Fabrykowski-Gupta variants
finite:     several machines with orders 3,3,3
```

No machine beats the Gupta-Sidki value. The six machines at `0.32075`
have level orders `3, 81, 19683` and class numbers `3, 17, 99`, the
same invariants as the Gupta-Sidki group, and are section variants of
it. The level-4 computation for the Gupta-Sidki representative gives
`eta4 = 0.3241`, slightly above `eta3`.

The small ternary family has no decaying exponent. A subexponential
construction needs a different representation-theoretic module, or a
larger automaton family, where the class-number multiplier grows
subpolynomially in the kernel size.

## The widened section scan

The section set was widened to words in `a` and `b`:
`{identity, a, a^-1, b, b^-1, ab, a^-1 b, a b^-1}`, giving `8^3 = 512`
machines. The scan output is in `gs3_wide.out`. It found 114 machines
with `eta3 < 0.3208`, but most are Gupta-Sidki variants.

The lowest values are

```
sections of b        eta3      level exponents   level classes
ab, a, ab^-1         0.183     1, 2, 3           3, 9, 11
ab, a, a             0.290     1, 2, 4           3, 9, 17
```

Neither survives. Their next-level exponents are

```
ab, a, ab^-1:  eta4 = 0.451   (levels 4,5: orders 3^4, 3^7; classes 17, 75)
ab, a, a:      eta4 = 0.545   (levels 3,4: orders 3^4, 3^9; classes 17, 339)
```

The low `eta3` values are small-level transients. The exponent rises at
the next level. The detailed output is in `slow_candidates.out`.

The Gupta-Sidki group remains the best self-similar group found, with
`eta ~ 0.32`. No machine in the widened family has a decaying exponent.

## The FR package group

The FR package's built-in `GuptaSidkiGroup` is a different
normalization. Its level quotients have orders `3^7` and `3^19`, not
`3^9` and `3^23`. The level-4 computation gives

```
level 3: order 3^7,  classes 59
level 4: order 3^19, classes 18091
```

The per-level exponent at level 4 is

    log(18091/59) / log(3^19/3^7) = 0.434,

above 1/3. This group is not the promising one and is recorded to avoid
confusing it with the standard Gupta-Sidki automaton.

## Reproduce the FR computation

```bash
gap -q <<'EOF'
LoadPackage("geometry_cohomology_gap");
G3 := PcGroup(GuptaSidkiGroup, 3);
G4 := PcGroup(GuptaSidkiGroup, 4);
Print(Size(G3), " ", NrConjugacyClasses(G3), "\n");
Print(Size(G4), " ", NrConjugacyClasses(G4), "\n");
QUIT;
EOF
```

The standard Gupta-Sidki automaton with orders 3, 81, 19683, 3^23 is
being reconstructed separately for the level-4 class computation.
