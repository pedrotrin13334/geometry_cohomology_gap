# A canonical section of the inverse map, refined

The general element is `G(m,n,Q) = C_m^n rtimes Q`, with the
presentation

`<a_1,...,a_n, Q | a_i^m, [a_i,a_j], rel(Q), t a_i t^-1 = a_{sigma_t(i)}>`.

The family is enlarged to m=2..6, n=2..5, with Q in
{C_n, V_4, D_n, F_20, A_n, S_n} and the degree-6 cyclic and
regular-S_3 actions. The joint section minimizes

`D^2 = (alpha-alpha_G)^2 + (iota-iota_G)^2 + w_q (q-q_G)^2`,

plus the description-length term `lambda log2 |G|`. The heat
capacity is tuned over a two-parameter weight grid: the base
total `t` and the base split `s`. The exceptional tiers are a
separate fallback, because the general family does not reach
them.

## The grid

* 37 generalized points.
* 125 S_n template points for the high-order tail.

| m | n | Q | order | classes | alpha | iota | q | q range |
|---|---|---|---|---|---|---|---|---|
| 2 | 2 | C2 | 8 | 5 | 0.774 | 0.333 | 0.306 | 0.300-1.000 |
| 2 | 3 | C3 | 24 | 8 | 0.654 | 0.346 | 0.223 | 0.214-1.000 |
| 2 | 3 | S3 | 48 | 10 | 0.595 | 0.463 | 0.180 | 0.180-1.000 |
| 2 | 4 | A4 | 192 | 16 | 0.527 | 0.473 | 0.163 | 0.165-1.000 |
| 2 | 4 | C4 | 64 | 13 | 0.617 | 0.333 | 0.184 | 0.177-1.000 |
| 2 | 4 | D4 | 128 | 20 | 0.617 | 0.429 | 0.159 | 0.159-1.000 |
| 2 | 4 | S4 | 384 | 20 | 0.503 | 0.534 | 0.128 | 0.125-1.000 |
| 2 | 4 | V4 | 64 | 16 | 0.667 | 0.333 | 0.174 | 0.173-1.000 |
| 2 | 5 | A5 | 384 | 32 | 0.582 | 0.688 | 0.140 | 0.142-1.000 |
| 2 | 5 | C5 | 160 | 16 | 0.546 | 0.317 | 0.154 | 0.147-1.000 |
| 2 | 5 | D5 | 320 | 20 | 0.519 | 0.399 | 0.142 | 0.143-1.000 |
| 2 | 5 | F20 | 640 | 22 | 0.478 | 0.464 | 0.130 | 0.128-1.000 |
| 2 | 6 | C6 | 384 | 28 | 0.560 | 0.301 | 0.133 | 0.133-1.000 |
| 2 | 6 | D6 | 768 | 38 | 0.548 | 0.374 | 0.120 | 0.124-1.000 |
| 2 | 6 | S3reg | 384 | 28 | 0.560 | 0.301 | 0.121 | 0.125-1.000 |
| 3 | 2 | C2 | 18 | 9 | 0.760 | 0.240 | 0.210 | 0.196-0.889 |
| 3 | 3 | C3 | 81 | 17 | 0.645 | 0.250 | 0.128 | 0.132-0.543 |
| 3 | 3 | S3 | 162 | 22 | 0.608 | 0.352 | 0.131 | 0.124-0.500 |
| 3 | 4 | A4 | 972 | 39 | 0.533 | 0.361 | 0.104 | 0.097-0.500 |
| 3 | 4 | C4 | 324 | 36 | 0.620 | 0.240 | 0.102 | 0.102-0.554 |
| 3 | 4 | D4 | 648 | 54 | 0.616 | 0.321 | 0.101 | 0.096-0.500 |
| 3 | 4 | S4 | 1944 | 51 | 0.519 | 0.420 | 0.095 | 0.088-0.500 |
| 3 | 4 | V4 | 324 | 45 | 0.659 | 0.240 | 0.116 | 0.102-0.543 |
| 3 | 5 | C5 | 1215 | 63 | 0.583 | 0.227 | 0.084 | 0.085-0.506 |
| 3 | 5 | D5 | 2430 | 72 | 0.549 | 0.295 | 0.086 | 0.082-0.500 |
| 4 | 2 | C2 | 32 | 14 | 0.761 | 0.200 | 0.215 | 0.197-0.938 |
| 4 | 3 | C3 | 192 | 32 | 0.659 | 0.209 | 0.127 | 0.131-0.527 |
| 4 | 3 | S3 | 384 | 40 | 0.620 | 0.301 | 0.135 | 0.126-0.500 |
| 4 | 4 | C4 | 1024 | 88 | 0.646 | 0.200 | 0.101 | 0.101-0.531 |
| 4 | 4 | D4 | 2048 | 119 | 0.627 | 0.273 | 0.100 | 0.096-0.500 |
| 4 | 4 | V4 | 1024 | 106 | 0.673 | 0.200 | 0.114 | 0.101-0.527 |
| 5 | 2 | C2 | 50 | 20 | 0.766 | 0.177 | 0.218 | 0.198-0.960 |
| 5 | 3 | C3 | 375 | 55 | 0.676 | 0.185 | 0.126 | 0.131-0.518 |
| 5 | 3 | S3 | 750 | 65 | 0.631 | 0.271 | 0.137 | 0.127-0.500 |
| 6 | 2 | C2 | 72 | 27 | 0.771 | 0.162 | 0.219 | 0.199-0.972 |
| 6 | 3 | C3 | 648 | 88 | 0.692 | 0.170 | 0.126 | 0.130-0.513 |
| 6 | 3 | S3 | 1296 | 98 | 0.640 | 0.250 | 0.138 | 0.128-0.500 |

## The joint section

* Median (alpha,iota) distance 0.038, mean 0.055.
* Within 0.10 86%.
* Median q penalty 0.013, mean 0.042.
* q tuned for 70 of 88 families.
* Median combined distance 0.050.

The lexicographic baseline, which matches (alpha,iota) first,
has median distance 0.035 and 94% within 0.10.

| tier | families | median alpha/iota | median q penalty | q tuned |
|---|---|---|---|---|
| alternating wreath towers | 3 | 0.259 | 0.200 | 0% |
| binary automata | 65 | 0.040 | 0.014 | 78% |
| branch groups | 5 | 0.021 | 0.011 | 100% |
| fiber tower | 1 | 0.271 | 0.019 | 100% |
| generalized Grigorchuk | 13 | 0.027 | 0.011 | 100% |
| growing rank | 1 | 0.213 | 0.200 | 0% |

## Section examples

| family | alpha | iota | q | chosen G(m,n,Q) | dist | q pen | tuned |
|---|---|---|---|---|---|---|---|
| a3_8217003050 | 0.627 | 0.433 | 0.315 | 2,4,D4 | 0.011 | 0.010 | yes |
| fg | 0.556 | 0.325 | 0.232 | 2,5,C5 | 0.012 | 0.011 | yes |
| a3_6ca04abc9f | 0.624 | 0.433 | 0.310 | 2,4,D4 | 0.009 | 0.015 | yes |
| a4b_5dde7a141a | 0.772 | 0.225 | 0.281 | 3,2,C2 | 0.019 | 0.003 | yes |
| a3_094aa47880 | 0.632 | 0.433 | 0.187 | 2,4,D4 | 0.016 | 0.010 | yes |
| a3_2890e318c6 | 0.772 | 0.225 | 0.278 | 3,2,C2 | 0.019 | 0.007 | yes |
| grig_112 | 0.664 | 0.222 | 0.285 | 3,4,V4 | 0.018 | 0.008 | yes |
| grig_1122 | 0.664 | 0.222 | 0.285 | 3,4,V4 | 0.018 | 0.008 | yes |
| grig_1123 | 0.664 | 0.222 | 0.285 | 3,4,V4 | 0.018 | 0.008 | yes |
| a4b_970c791a4d | 0.630 | 0.444 | 0.324 | 2,4,D4 | 0.020 | 0.001 | yes |
| a3_cf9be944d3 | 0.694 | 0.178 | 0.359 | 6,3,C3 | 0.008 | 0.019 | yes |
| a4b_60262579db | 0.633 | 0.421 | 0.286 | 2,4,D4 | 0.017 | 0.012 | yes |
| a3_d6047acb3c | 0.630 | 0.444 | 0.280 | 2,4,D4 | 0.020 | 0.005 | yes |
| basilica | 0.630 | 0.444 | 0.385 | 2,4,D4 | 0.020 | 0.005 | yes |
| grigorchuk | 0.577 | 0.473 | 0.292 | 2,3,S3 | 0.021 | 0.010 | yes |

## Reading the refinement

* The joint metric trades a small (alpha,iota) residual for a
  much better q. The q penalty is the price of the trade.
* The two-parameter weight grid enlarges the q range relative
  to the single base-versus-Q split. The q-tuned fraction is
  reported against the total.
* The generalized family now covers more low-channel points.
  The branch and Grigorchuk tiers remain near 0.02.
* The exceptional tiers are still outside the general family.
  The alternating towers, the fiber tower and the growing-rank
  family need a non-abelian iterated family. The report keeps
  them as a separate fallback rather than pretending they are
  covered.

## Caveats

* The weight grid is two-parameter, not the full simplex.
  A full vector would enlarge the q range further.
* The description length is a small tie-breaker. The joint
  metric weight `w_q = 1` is a modeling choice.
* The class numbers are exact only for the small grid and the
  order cap 3000.
* The high-order S_n tail has no q curve, so it carries a fixed
  q penalty in the joint section.
* The section is canonical on a fixed family, metric and
  tie-breaker. It is not a continuous inverse.

The tables are `canonical_grid`, `canonical_section` and
`canonical_section_summary`.
