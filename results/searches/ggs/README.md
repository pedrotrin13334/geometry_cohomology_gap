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
self-similar screens, `eta3 = 0.3208`, below `1/3`. The level-4 order is
`3^23` and the class number is not yet computed.

If `eta4` is also below `1/3`, the Gupta-Sidki type is a self-similar
infinite coclass group whose class growth is slower than the cube-root
barrier. This is the decisive open test.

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
