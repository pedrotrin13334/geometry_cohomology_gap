# geometry_cohomology_gap

A GAP package for centralizer-based cohomological computations on finite groups
and finite level quotients of self-similar groups.

## Why this package

`cohomolo` and the module-coefficient functions of HAP compute cohomology with
abelian coefficients. They do not accept a non-abelian kernel. They also do
not compute the centralizer profile of a normalized section, the conjugation
cloud metric, or the Fisher-colored orbital and Schreier data used here.

This package provides:

- `CentralizerSpectrum(G)`: the spectrum of `|C_G(g)|` from conjugacy classes,
  without enumerating the elements of `G`.
- `CloudDistanceMatrix(G)`: the squared Hellinger distance matrix of the
  conjugation clouds, for small groups.
- `ExtensionProfile(E, N)`: the Fisher profile of an extension
  `1 -> N -> E -> Q -> 1`, including non-abelian `N`.
- `SelfSimilarLevelQuotient(G, n)` and `GrigorchukLevel(n)`: finite level
  quotients of FR self-similar groups.
- `OrbitalRank(G, X)` and `ColoredBettiNumbers(G, X, gens)`: orbital and
  colored Schreier data without materializing the flag complex.
- `SectionProfileC(E, N)`: the C kernel for streaming section enumeration,
  with the pure-GAP `ExtensionProfile` as the reference implementation.
- `GibbsBarcodeC(G, X, gens, theta)`: the C kernel for the Gibbs state and
  barcode, with the pure-GAP `ColoredSchreierBarcode` as the reference.
- `NottinghamClassNumber(p, t)`: the class number of the finite Nottingham
  quotient of order `p^(t-1)`, computed by the C enumerator.
- `TwistPair(E, N)`, `OrbitalComplex(G, X)`, `ColoredSchreierBarcode(G, X,
  gens, theta)`, and `ResidualLoss(pi, g)`.

## Installation

The package requires GAP 4.12 or newer. The self-similar functions require the
`FR` package. For a user-local install:

```bash
ln -s /path/to/geometry_cohomology_gap ~/.gap/pkg/geometry_cohomology_gap
cd /path/to/geometry_cohomology_gap && make
```

The second command builds the optional C kernel in
`bin/<GAPInfo.Architecture>/`. Without it the package still loads, and
`SectionProfileC` reports that the kernel is unavailable.

Then in GAP:

```gap
LoadPackage("geometry_cohomology_gap");
```

## Examples

```gap
gap> G := SmallGroup(8,3);;
gap> CentralizerSpectrum(G).spectrum;
[ [ 4, 6 ], [ 8, 2 ] ]

gap> N := First(NormalSubgroups(G), N -> Size(N)=4 and IdGroup(N)=[4,2]);;
gap> r := ExtensionProfile(G,N);;
gap> r.minDistinct;
1
gap> r.profiles[1];
[ [ 8, 4 ] ]

gap> s := GrigorchukSpectrum(2);;
gap> s.spectrum;
[ [ 4, 6 ], [ 8, 2 ] ]
```

## Results

The `results/` directory contains raw GAP outputs, reproducibility scripts, and
tables. See `results/README.md`.

## Status

Version 0.1.0 is the first validated core. Three C kernels are implemented:
the section enumerator, the Gibbs barcode, and the Nottingham class-number
enumerator. The first two are tested against their pure-GAP reference
implementations. The Nottingham enumerator is tested against GAP class
numbers for order exponents up to 12 and against its own arithmetic checks.
