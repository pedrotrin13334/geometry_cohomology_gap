# Complexity bounds and atlas limits

The table `complexity_bounds` records the explicit bounds. The level
index enters through `N = |X|^n` and `|G_n|`.

| function | time | memory | hard limit | atlas limit |
|---|---|---|---|---|
| `CentralizerSpectrum` | polynomial in \|G\| | O(\|G\|) | none | \|G\| <= 200000 in the campaign |
| `CloudDistanceMatrix` | O(\|G\|^2) | O(\|G\|^2) | none | small groups only |
| `ExtensionProfile` | O(\|N\|^(\|Q\|-1) \|Q\|^2) | O(\|E\|^2) | small instances | reference implementation |
| `SectionProfileC` | O(L (\|Q\|-1)^2) | O(\|E\|^2 + \|Q\|^2 + \|E\|) | \|E\| <= 4096 | L <= 100000000 sections |
| `GibbsBarcodeC` | O(g N^2 log(1/eps) + E log E) | O(N^2) | N <= 1024 | binary levels up to 10 |
| `OrbitalRank` | O(\|G\| \|X\|^2) | O(\|X\|^2) | none | \|X\| <= 1024 |
| `ColoredBettiNumbers` | O(\|gens\| \|X\| + E log E) | O(\|X\|^2) | none | \|X\| <= 1024 |
| `NottinghamClassNumber` | exponential in t | O(p^(t-1)) | small p and t | tested small parameters |
| `SpectralLevel` | O(N^3) | O(N^2) | N <= 1024 | binary levels up to 10 |
| `CampaignLevel` | polynomial in \|G_n\| | O(\|G_n\|) | \|G_n\| <= 200000 | 86 families |

The section kernel is the only exponential enumerator. Its full
section count is `|N|^(|Q|-1)`, so a complete histogram is
available only for small kernels or small quotients. Basilica level
3 is the largest complete case in the atlas, with 2,097,152
sections and 102,760,448 cocycle values.

The spectral computations are dense eigensolves and stop at 1024
vertices, which is binary level 10. The campaign class and centralizer
computations stop at group order 200,000, except for the fiber tower
spectrum, which uses the specialized 400-point action.
