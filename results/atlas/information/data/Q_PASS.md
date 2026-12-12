# The q pass on the Monte Carlo sweep

The generating-set heat capacity `q` is computed exactly as in
`gibbs_entropy.py`: the uniform Laplacian of the level action,
`q = Var(eigenvalues(L))`. The distortion margin is
`delta = q - alpha + iota`.

* 800 samples attempted, 800 with q.
* q mean 0.324, median 0.263.
* delta mean -0.365, positive at 9%.
* gap exponent g mean 4.677, q <= g at 51%.

| kind | samples | mean q | mean gap | mean g | q<=g | mean delta | positive |
|---|---|---|---|---|---|---|---|
| automaton | 792 | 0.324 | 0.082 | 4.748 | 51% | -0.370 | 9% |
| fr | 8 | 0.303 | 0.174 | 0.940 | 100% | +0.118 | 50% |

Top positive margins:

| name | kind | alpha | iota | q | gap | g | delta | degree |
|---|---|---|---|---|---|---|---|---|
| auto_011953 | automaton | 0.438 | 1.000 | 0.427 | 0.138 | 0.903 | +0.990 | 9 |
| auto_025434 | automaton | 0.408 | 1.000 | 0.389 | 0.217 | 0.696 | +0.981 | 9 |
| fr_hanoi3_n2 | fr | 0.408 | 1.000 | 0.321 | 0.232 | 0.664 | +0.913 | 9 |
| auto_035131 | automaton | 0.431 | 0.903 | 0.405 | 0.000 | 12.833 | +0.877 | 16 |
| auto_015357 | automaton | 0.431 | 0.903 | 0.389 | 0.232 | 0.664 | +0.861 | 9 |
| auto_002498 | automaton | 0.431 | 0.903 | 0.386 | 0.229 | 0.671 | +0.858 | 9 |
| auto_039152 | automaton | 0.431 | 0.903 | 0.342 | 0.170 | 0.806 | +0.814 | 9 |
| auto_022118 | automaton | 0.431 | 0.903 | 0.280 | 0.211 | 0.708 | +0.752 | 9 |
| auto_051468 | automaton | 0.438 | 1.000 | 0.184 | 0.528 | 0.290 | +0.747 | 9 |
| auto_039580 | automaton | 0.438 | 0.786 | 0.394 | 0.187 | 0.763 | +0.743 | 9 |
| auto_001223 | automaton | 0.431 | 0.903 | 0.270 | 0.342 | 0.488 | +0.742 | 9 |
| auto_047678 | automaton | 0.431 | 0.903 | 0.243 | 0.123 | 0.953 | +0.715 | 9 |
| auto_039193 | automaton | 0.431 | 0.903 | 0.210 | 0.238 | 0.654 | +0.682 | 9 |
| auto_035960 | automaton | 0.431 | 0.903 | 0.204 | 0.285 | 0.572 | +0.676 | 9 |
| auto_000576 | automaton | 0.431 | 0.903 | 0.204 | 0.092 | 1.087 | +0.676 | 9 |

The atlas reference values are branch q 0.299, automata q 0.282,
Grigorchuk q 0.285, towers q 0.043. The pass checks whether the
new self-similar and pro-p levels land in the same margin regions.

Tables: `q_pass`, `q_pass_summary` in `data/q_pass.sqlite`.

## Denominator correction

The 51% q <= g figure counts the 372 samples with gap = 0 as q > g.
Those are disconnected level actions, where the spectral gap is zero
and the transitivity hypothesis of the gap theorem fails. Excluding
them, on the 428 connected samples:

* q <= g: 95.8% (named fr 100%, automata 95.7%).
* delta_g > 0: 80.4% (fr 100%, automata 80.0%).
* Mean delta_g: 4.08 (fr 0.754, automata 4.14).

The gap-margin is very conservative. The largest delta_g values are
the abelian a=1, iota=0 automata with g about 26, where the q-margin
is negative and the distortion is trivial. The correlation between q
and g is 0.174, so q is not a proxy for g. The q-margin remains the
selective criterion on the q <= g side. The gap-margin is the
conservative fallback and needs the mixing-time hypothesis to avoid
over-flagging.
