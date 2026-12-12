# Torsion versus torsion-free distortion

Cleary proved that `Z wr Z` is at least exponentially distorted in
Baumslag's finitely presented metabelian group. The mechanism is
the element `a^(s^n) = (1+x)^n`. Its coefficients are the binomial
coefficients, whose sum is `2^n`. The lamplighter word length is
exponential in `n`, while the ambient word length is `n`.

The self-similar metabelian groups of Kochloukova-Sidki use torsion
lamplighters `C_p wr Z^d`. There the coefficients are reduced
modulo `p`, so their sum is at most `(p-1)(n+1)`, and the
lamplighter word length is at most `2n + (p-1)(n+1)`, linear in
`n`. The exponential distortion mechanism is unavailable.

For a configuration `sum c_k t^k a t^-k`, the number of lamp
toggles is at least `S(n) = sum c_k`, because each occurrence of
the lamp generator contributes one toggle. The word length is at
most `2n + S(n)`, by walking to the far end of the support and
back. So the distortion is exponential exactly when `S(n)` grows
exponentially.

| n | torsion-free S(n) | p=2 S(n) | p=3 S(n) | ambient | p=2 length | p=3 length |
|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 1 | 2 | 2 | 2 | 1 | 4 | 4 |
| 2 | 4 | 2 | 4 | 2 | 6 | 8 |
| 3 | 8 | 4 | 2 | 3 | 10 | 8 |
| 4 | 16 | 2 | 4 | 4 | 10 | 12 |
| 5 | 32 | 4 | 8 | 5 | 14 | 18 |
| 6 | 64 | 4 | 4 | 6 | 16 | 16 |
| 7 | 128 | 8 | 8 | 7 | 22 | 22 |
| 8 | 256 | 2 | 13 | 8 | 18 | 29 |
| 9 | 512 | 4 | 2 | 9 | 22 | 20 |
| 10 | 1024 | 4 | 4 | 10 | 24 | 24 |
| 11 | 2048 | 8 | 8 | 11 | 30 | 30 |
| 12 | 4096 | 4 | 4 | 12 | 28 | 28 |
| 13 | 8192 | 8 | 8 | 13 | 34 | 34 |
| 14 | 16384 | 8 | 16 | 14 | 36 | 44 |
| 15 | 32768 | 16 | 8 | 15 | 46 | 38 |
| 16 | 65536 | 2 | 16 | 16 | 34 | 48 |
| 17 | 131072 | 4 | 26 | 17 | 38 | 60 |
| 18 | 262144 | 4 | 4 | 18 | 40 | 40 |
| 19 | 524288 | 8 | 8 | 19 | 46 | 46 |
| 20 | 1048576 | 4 | 13 | 20 | 44 | 53 |

The torsion-free column doubles. The p=2 and p=3 columns stay
linear. A tower with finite local groups is in the torsion case,
so the known exponential distortion mechanism of Baumslag's group
cannot be reused. This is the torsion obstruction to the
distortion escape.

The table is `distortion_check`.
