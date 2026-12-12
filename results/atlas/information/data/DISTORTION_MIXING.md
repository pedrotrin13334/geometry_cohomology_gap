# Direct distortion and mixing measurement (D4)

The ledger's D4 asks for a direct comparison of the level
distortion and the inverse spectral gap. For a level group
$P$ acting on $N = d^n$ points with the symmetric generating
set, the script computes the exact Cayley diameter $D$, the
class entry diameter, and the normalized spectral gap.
Since $N^g = 1/\mathrm{gap}$, the mixing-time hypothesis
$D \ge c N^g$ becomes the test $D\cdot\mathrm{gap} \ge c$.

## Method

* Build the level group from the named FR group or the Mealy
  automaton at level $n$.
* Export the generator images and the conjugacy classes from
  GAP.
* BFS on the level group with the symmetric generating set.
  The BFS is exact and the reached order is checked against
  the group order.
* The class entry diameter is the largest, over classes, of the
  minimum word length of an element of the class. This is the
  quantity L1 needs to put one representative of every class
  in a ball.
* The gap is the second eigenvalue of the same normalized
  Laplacian used in the q pass.

## Results

| source | name | n | degree | log2 order | classes | D | entry | gap | g | D*gap | D/mixing |
|---|---|---|---|---|---|---|---|---|---|---|---|
| channel | auto_001223 | 2 | 9 | 10.34 | 22 | 7 | 6 | 0.3425 | 0.4877 | 2.397 | 0.334 |
| channel | auto_002498 | 2 | 9 | 10.34 | 22 | 6 | 5 | 0.2292 | 0.6705 | 1.375 | 0.192 |
| channel | auto_011953 | 2 | 9 | 9.34 | 17 | 11 | 8 | 0.1376 | 0.9026 | 1.514 | 0.234 |
| channel | auto_015357 | 2 | 9 | 10.34 | 22 | 11 | 10 | 0.2324 | 0.6641 | 2.556 | 0.357 |
| channel | auto_022118 | 2 | 9 | 10.34 | 22 | 6 | 5 | 0.2112 | 0.7076 | 1.267 | 0.177 |
| channel | auto_025434 | 2 | 9 | 9.34 | 14 | 11 | 6 | 0.2168 | 0.6957 | 2.385 | 0.368 |
| channel | auto_039152 | 2 | 9 | 10.34 | 22 | 6 | 4 | 0.1701 | 0.8061 | 1.021 | 0.142 |
| channel | auto_047678 | 2 | 9 | 10.34 | 22 | 9 | 6 | 0.1232 | 0.9530 | 1.109 | 0.155 |
| fr | basilica | 1 | 2 | 1.00 | 2 | 1 | 1 | 1.0000 | 0.0000 | 1.000 | 1.443 |
| fr | basilica | 2 | 4 | 3.00 | 5 | 4 | 4 | 0.2929 | 0.8858 | 1.172 | 0.563 |
| fr | basilica | 3 | 8 | 6.00 | 13 | 8 | 8 | 0.0990 | 1.1120 | 0.792 | 0.190 |
| fr | basilica | 4 | 16 | 12.00 | 64 | 16 | 16 | 0.0364 | 1.1949 | 0.583 | 0.070 |
| fr | fg3 | 1 | 3 | 1.58 | 3 | 1 | 1 | 0.7500 | 0.2619 | 0.750 | 0.683 |
| fr | fg3 | 2 | 9 | 6.34 | 17 | 6 | 6 | 0.1376 | 0.9026 | 0.826 | 0.188 |
| fr | fg3 | 3 | 27 | 15.85 | 169 | 20 | 20 | 0.0233 | 1.1406 | 0.466 | 0.042 |
| fr | grigorchuk | 1 | 2 | 1.00 | 2 | 1 | 1 | 0.5000 | 1.0000 | 0.500 | 0.721 |
| fr | grigorchuk | 2 | 4 | 3.00 | 5 | 4 | 4 | 0.1910 | 1.1942 | 0.764 | 0.367 |
| fr | grigorchuk | 3 | 8 | 7.00 | 20 | 8 | 8 | 0.0505 | 1.4357 | 0.404 | 0.083 |
| fr | grigorchuk | 4 | 16 | 12.00 | 61 | 24 | 24 | 0.0128 | 1.5720 | 0.307 | 0.037 |
| fr | gs3 | 1 | 3 | 1.58 | 3 | 1 | 1 | 0.7500 | 0.2619 | 0.750 | 0.683 |
| fr | gs3 | 2 | 9 | 4.75 | 11 | 4 | 4 | 0.3170 | 0.5229 | 1.268 | 0.385 |
| fr | gs3 | 3 | 27 | 11.09 | 59 | 12 | 12 | 0.0712 | 0.8017 | 0.854 | 0.111 |
| fr | hanoi3 | 1 | 3 | 2.58 | 3 | 2 | 2 | 1.0000 | 0.0000 | 2.000 | 1.116 |
| fr | hanoi3 | 2 | 9 | 9.34 | 14 | 10 | 8 | 0.2324 | 0.6641 | 2.324 | 0.359 |
| random | auto_14715 | 6 | 64 | 7.00 | 35 | 33 | 32 | 0.0032 | 1.3805 | 0.106 | 0.022 |
| random | auto_15354 | 5 | 32 | 5.00 | 32 | 16 | 16 | 0.0038 | 1.6047 | 0.061 | 0.018 |
| random | auto_2183 | 3 | 27 | 6.00 | 28 | 6 | 6 | 0 | n/a | n/a | n/a |
| random | auto_3062 | 3 | 27 | 7.58 | 14 | 6 | 4 | 0 | n/a | n/a | n/a |
| random | auto_3580 | 4 | 81 | 5.17 | 9 | 4 | 3 | 0 | n/a | n/a | n/a |
| random | auto_3943 | 4 | 16 | 5.00 | 11 | 16 | 16 | 0.0102 | 1.6525 | 0.164 | 0.047 |
| random | auto_4321 | 4 | 81 | 7.00 | 20 | 10 | 9 | 0 | n/a | n/a | n/a |
| random | auto_4431 | 5 | 32 | 8.00 | 34 | 6 | 6 | 0.2483 | 0.4020 | 1.490 | 0.269 |
| random | auto_4820 | 4 | 81 | 5.00 | 11 | 16 | 16 | 0 | n/a | n/a | n/a |
| random | auto_5176 | 4 | 81 | 10.58 | 35 | 13 | 10 | 0 | n/a | n/a | n/a |
| random | auto_5556 | 6 | 64 | 9.00 | 32 | 8 | 8 | 0.0963 | 0.5627 | 0.770 | 0.123 |
| random | auto_8740 | 2 | 16 | 9.17 | 25 | 6 | 5 | 0.3151 | 0.4166 | 1.890 | 0.297 |

## Findings

* Connected levels: 30 of 36.
* $D\cdot\mathrm{gap}$ ranges from 0.061 to 2.556 with median 0.927.
* The class entry diameter times gap has median 0.809.
* The fraction with $D\cdot\mathrm{gap} \ge 1$ is 0.50, and with $\ge 0.1$ is 0.97.
* The median ratio of the diameter to the spectral mixing bound $\log|P|/\mathrm{gap}$ is 0.213.


The named families show the trend behind the medians.

| group | deepest n | D | diameter exponent | g | exponent - g | D*gap |
|---|---|---|---|---|---|---|
| basilica | 4 | 16 | 1.000 | 1.195 | -0.195 | 0.583 |
| fg3 | 3 | 20 | 0.909 | 1.141 | -0.232 | 0.466 |
| grigorchuk | 4 | 24 | 1.146 | 1.572 | -0.426 | 0.307 |
| gs3 | 3 | 12 | 0.754 | 0.802 | -0.048 | 0.854 |
| hanoi3 | 2 | 10 | 1.048 | 0.664 | +0.384 | 2.324 |

On the deepest measured level of Grigorchuk, Basilica,
FG3 and GS3 the diameter exponent is below g. Hanoi3 at
level 2 is the exception, with exponent 1.05 against
g 0.66. In the four families where a level trend exists,
the finite lower bound does not track N^g and D*gap
decreases with level. This weakens the lower-bound test
but does not refute the hypothesis, because the infinite
distortion can exceed the level diameter.

The level diameter is a lower bound for the word length of the
level classes in the infinite group. A bounded-below
$D\cdot\mathrm{gap}$ therefore passes the mixing-time test
on the lower-bound side. It does not prove the infinite
distortion bound, and it does not settle L2.

The class entry diameter is the relevant quantity for L1. In
the measured rows it is close to the full diameter, so the
ball that contains one representative of every class is
roughly as large as the ball that contains every element.

## What this changes

* D4 moves from open to partial on the small-level sample.
* L3 gains the direct $D\cdot\mathrm{gap}$ check that was
  missing.
* L2 remains open. The measurement is finite and gives a
  lower bound, not the infinite distortion.
* L1 remains conditional on distinctness and uniform
  distortion, but the class entry distances are now measured
  at the small levels.

Tables: `distortion_mixing` and
`distortion_mixing_summary`.
