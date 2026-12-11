# p-local wreath experiment

The class number is computed by the Burnside profile formula, not by
enumerating the wreath product. Four variants are compared:

- `UT3_Q`: `UT_3(F_p) wr Q_n`, with `Q_n` a Sylow p-subgroup of `S_n`.
- `SylowA5_Q`: `Sylow_p(A5) wr Q_n`.
- `UT3_S`: `UT_3(F_p) wr S_n`.
- `A5_S`: `A5 wr S_n`, the original growing-rank family.

The last two are not pro-p. They isolate the effect of the base and
the top separately.

## p = 2

| n | UT3_Q | SylowA5_Q | UT3_S | A5_S |
|---:|---:|---:|---:|---:|
| 2 | 0.6174 | 0.7615 | 0.6174 | 0.3373 |
| 3 | 0.6644 | 0.8296 | 0.5198 | 0.2966 |
| 4 | 0.5230 | 0.6268 | 0.4564 | 0.2683 |
| 5 | 0.5649 | 0.6842 | 0.4101 | 0.2465 |
| 6 | 0.5531 | 0.6689 | 0.3748 | 0.2293 |
| 7 | 0.5796 | 0.7057 | 0.3467 | 0.2152 |
| 8 | 0.4745 | 0.5576 | 0.3238 | 0.2034 |
| 9 | 0.5009 | 0.5930 | 0.3045 | 0.1933 |
| 10 | 0.5008 | 0.5940 | 0.2881 | 0.1845 |
| 11 | 0.5208 | 0.6211 | 0.2739 | 0.1768 |
| 12 | 0.4903 | 0.5800 | 0.2615 | 0.1700 |

## p = 3

| n | UT3_Q | SylowA5_Q | UT3_S | A5_S |
|---:|---:|---:|---:|---:|
| 2 | 0.7276 | 1.0000 | 0.5963 | 0.3373 |
| 3 | 0.5606 | 0.6447 | 0.5168 | 0.2966 |
| 4 | 0.5991 | 0.7158 | 0.4622 | 0.2683 |
| 5 | 0.6232 | 0.7632 | 0.4217 | 0.2465 |
| 6 | 0.5606 | 0.6447 | 0.3901 | 0.2293 |
| 7 | 0.5824 | 0.6842 | 0.3645 | 0.2152 |
| 8 | 0.5991 | 0.7158 | 0.3433 | 0.2034 |
| 9 | 0.5103 | 0.5201 | 0.3253 | 0.1933 |
| 10 | 0.5295 | 0.5544 | 0.3097 | 0.1845 |
| 11 | 0.5455 | 0.5841 | 0.2962 | 0.1768 |
| 12 | 0.5226 | 0.5494 | 0.2842 | 0.1700 |

## p = 5

| n | UT3_Q | SylowA5_Q | UT3_S | A5_S |
|---:|---:|---:|---:|---:|
| 2 | 0.6974 | 1.0000 | 0.5932 | 0.3373 |
| 3 | 0.6974 | 1.0000 | 0.5276 | 0.2966 |
| 4 | 0.6974 | 1.0000 | 0.4810 | 0.2683 |
| 5 | 0.5913 | 0.6706 | 0.4454 | 0.2465 |
| 6 | 0.6081 | 0.7176 | 0.4171 | 0.2293 |
| 7 | 0.6203 | 0.7529 | 0.3938 | 0.2152 |
| 8 | 0.6295 | 0.7804 | 0.3741 | 0.2034 |
| 9 | 0.6368 | 0.8023 | 0.3572 | 0.1933 |
| 10 | 0.5913 | 0.6706 | 0.3425 | 0.1845 |
| 11 | 0.6004 | 0.6959 | 0.3295 | 0.1768 |
| 12 | 0.6081 | 0.7176 | 0.3179 | 0.1700 |

## Reading

The symmetric top preserves the subexponential decay. `UT3_S` falls
from 0.617 at n=2 to 0.262 at n=12 for p=2, closely following the
`A5_S` sequence. The class-poor base does what it should when the top
is the full symmetric group.

The pro-p top does not. `UT3_Q` stays near 0.49 to 0.66 for p=2,
near 0.51 to 0.56 for p=3, and near 0.59 for p=5. The naive
`SylowA5_Q` is even more class-rich, near 0.58 to 0.83. The Sylow
p-subgroup of `S_n` is too small to fuse the decorations, so the class
number grows exponentially with the log order and the exponent has a
positive limit.

The first try fails. Replacing both factors by p-groups gives a
pro-p group, but it loses the class-poor mechanism. A better pro-p
replacement needs a top group larger than the Sylow p-subgroup.

## What the construction is

For each fixed `n`, `UT_3(F_p) wr Q_n` is an ordinary wreath product.
The sequence over `n` is a family of wreath products, not a single
infinite wreath product. An inverse limit of compatible stages is a
pro-p group with a wreath recursion. It should be called an iterated
wreath product or a pro-p wreath recursion, not a single wreath
product. A single pro-p wreath product requires a fixed pro-p top
group, for example a pro-p Iwahori or a pro-p branch group.
