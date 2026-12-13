# Property map and reverse map

Working synthesis, 2026-12-12. The map sends each construction to the
axis vector and a property profile. The reverse map sends a property
profile to the constructions that realize it and marks the empty
regions. The empty regions are the theory's targets.

## 1. Feature space

Axis coordinates: \(\alpha,\iota,q,\mathcal G\), the level, the
\(\alpha\) trend or exact limit, and the level-order growth.

Property columns: word growth, conjugacy growth, finite generation,
finite presentation, branch, just-infinite, torsion, class-poor level,
and Guba-Sapir status.

## 2. The map

| family | level | alpha | iota | q | G | alpha trend | word | conjugacy | FG | FP | branch/torsion | level class | status |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|---|
| Grigorchuk | 5 | 0.4215 | 0.5455 | 0.3115 | 0.756 | falls | intermediate | intermediate | yes | no | branch, torsion | rich | not a candidate |
| Basilica | 4 | 0.5000 | 0.5000 | 0.3438 | 0.786 | falls | exponential | open | yes | no | weakly branch, torsion-free | rich | open |
| GS3 | 3 | 0.5302 | 0.4286 | 0.2608 | 0.730 | falls | exponential | open | yes | no | branch, torsion 3 | rich | open |
| Hanoi | 2 | 0.4076 | 0.2768 | 0.3210 | 0.588 | falls | exponential | open | yes | no | branch | rich | open |
| Fabrykowski-Gupta | 3 | 0.4669 | 0.4000 | 0.2423 | 0.661 | falls | intermediate (literature) | open | yes | no | branch, torsion-free | rich | open |
| Aleshin (F3) | 6 | 0.5891 | 0.1429 | 0.1667 | 0.629 | falls | exponential | exponential | yes | yes | free group | falls | not a candidate |
| 648 sibling | 2 | 0.4376 | 0.2768 | 0.4275 | 0.671 | falls | open | open | open | open | open | conditional floor | open |
| fiber tower | 3 | 0.3895 | 0.0376 | 0.1408 | 0.416 | falls | exponential | open | yes | open | open | collapses | open |
| growing alternating | 2 | 0.2071 | 0.1221 | 0.1010 | 0.261 | to 0 | exponential | exponential | no | no | wreath, not FG | poor | not a candidate |
| V4(A4) | 3 | 0.2865 | 0.2381 | 0.0512 | 0.376 | limit 0.2662 | exponential | exponential | yes | yes | branch, torsion | rich | not a candidate |
| V10(A10) | 3 | 0.1138 | 0.0991 | 0.0296 | 0.154 | limit 0.1127 | exponential | expected exponential | yes | yes | branch, torsion | rich | not a candidate |
| V4(S4) | 3 | 0.2682 | 0.2381 | 0.1007 | 0.373 | limit 0.2471 | exponential | expected | yes | yes | branch | rich | not a candidate |
| Houghton-like H3(Ginf) | quotients | 0.514 | open | open | open | to 0 on quotients | exponential | exponential | yes | yes | not branch | poor on quotients | not a candidate |
| pro-p UT3(Z/4) | finite | 0.7432 | 0 | 0.1250 | 0.753 | class-rich | open (pro-p) | open | pro-p | open | torsion pro-p | rich | open |
| pro-p UT3(F2) | finite | 0.7740 | 0 | 0.3333 | 0.843 | class-rich | open | open | pro-p | open | torsion 2 | rich | open |
| pro-p congruence K2,2 | finite | 1.0000 | 0 | 0.3333 | 1.055 | class-rich | open | open | pro-p | open | abelian pro-p | rich | open |
| Rattaggi Sigma_0 | - | - | - | - | - | - | exponential | open | yes | yes | simple, torsion-free | - | open |
| Thompson F | - | - | - | - | - | - | exponential | exponential | yes | yes | torsion-free | - | not a candidate |
| free F2 | - | - | - | - | - | - | exponential | exponential | yes | yes | free | - | not a candidate |
| Heisenberg | finite quotients | pro-p UT3 rows | | | | class-rich | polynomial | polynomial | yes | yes | nilpotent | rich | not a candidate |

Rows without axes are property-only entries. The Aleshin and
Houghton-like rows are the bridge exceptions: the level class exponent
falls while the infinite group has exponential conjugacy growth.

## 3. Reverse map

| profile | constructions | axis region |
|---|---|---|
| FP, exponential word, exponential conjugacy, class-rich | Aleshin F3, Houghton-like, Thompson F, free groups, fixed towers | alpha 0.11 to 0.59, q 0.03 to 0.17, iota 0.10 to 0.24 |
| FG, not FP, branch, exponential word, conjugacy open | Basilica, GS3, Hanoi, FG | alpha 0.41 to 0.53, q 0.24 to 0.34, iota 0.28 to 0.50 |
| FG, not FP, branch, intermediate word, intermediate conjugacy | Grigorchuk | alpha 0.42, iota 0.55, q 0.31 |
| not FG, class-poor level, exponential word | growing alternating tower, growing-degree tower | alpha, iota, q small, index about 0.26 |
| FG, not FP, class-poor level | inverse-limit group, Bishop-Schesler, pro-p self-similar | alpha small, iota small, level orders slow |
| FP, class-poor level, exponential conjugacy | Houghton-like, Aleshin | alpha falls, infinite growth exponential |
| pro-p, class-rich, small q | UT and congruence quotients | alpha 0.59 to 1.0, q 0.06 to 0.33, iota 0 or 0.48 |

## 4. The empty regions

The map has two important empty regions.

1. **Finitely presented, exponential word growth, subexponential
   conjugacy growth.** This is the Guba-Sapir target. No family in the
   atlas lies here. The class-poor level towers are not finitely
   presented or not finitely generated. The finitely presented groups
   with class-poor levels, Aleshin and the Houghton-like group, have
   exponential conjugacy growth. The region is the hole the theory is
   trying to fill.

2. **Finitely presented, intermediate word growth.** No family in the
   atlas lies here. The Grigorchuk and Fabrykowski-Gupta groups have
   intermediate growth and are not finitely presented. A finitely
   presented intermediate-growth group is a well-known open problem,
   and it is a prerequisite for some routes to a Guba-Sapir
   counterexample.

The reverse map therefore says: a counterexample has to enter the first
empty region. The known constructions cannot be deformed into it by
changing the local group or the degree alone, because the fixed-tower
law keeps a positive alpha floor and finite presentability together,
while the class-poor towers lose finite generation or finite
presentability. The missing mechanism is the level-to-infinite
transport, not another finite quotient.

## 5. The laws behind the map

- L1 fixed-tower limit. Positive alpha floor under
  \(k(H)^{d-1}>|H|\). The fixed towers are finitely presented and not
  class-poor.
- L2 local-group law. The floor increases with local class richness.
- L3 class-poor versus finitely presented. The class-poor level towers
  are not finitely presented or not finitely generated. The two
  exceptions, Aleshin and Houghton-like, are finitely presented with
  exponential conjugacy growth.
- L4 cloud-Gibbs failure. The sibling has \(q>\alpha\). There is no
  universal axis ordering.
- L5 axis ordering. The index ranks the branch groups above the
  class-poor towers. Empirical and coordinate dependent.
- L6 word-group separation. Open. The data so far suggest that a single
  profile point does not separate finite presentation. The alpha trend
  and the level-order growth are the candidates.

## 6. Complexity reading

The data support a partial answer to "A carries more information than
B": complexity is not a single scalar. The three axes measure different
information: class information, extension or action information, and
spectral Gibbs information. The branch groups with rich local data sit
high in the index, the class-poor towers sit low, and the free group
Aleshin sits high on alpha but low on iota and q. The order is a partial
order, and the index is a convenience. The property map, not the index,
is the representation space. The reverse map is the lookup from
properties to constructions.
