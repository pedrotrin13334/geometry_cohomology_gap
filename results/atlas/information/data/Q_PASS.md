# The q pass on the Monte Carlo sweep

The generating-set heat capacity `q` is computed exactly as in
`gibbs_entropy.py`: the uniform Laplacian of the level action,
`q = Var(eigenvalues(L))`. The distortion margin is
`delta = q - alpha + iota`.

* 8 samples attempted, 8 with q.
* q mean 0.303, median 0.280.
* delta mean +0.118, positive at 50%.

| kind | samples | mean q | mean alpha | mean iota | mean delta | positive |
|---|---|---|---|---|---|---|
| fr | 8 | 0.303 | 0.637 | 0.451 | +0.118 | 50% |

Top positive margins:

| name | kind | alpha | iota | q | delta | degree |
|---|---|---|---|---|---|---|
| fr_hanoi3_n2 | fr | 0.408 | 1.000 | 0.321 | +0.913 | 9 |
| fr_basilica_n3 | fr | 0.617 | 0.500 | 0.375 | +0.258 | 8 |
| fr_gs3_n3 | fr | 0.530 | 0.429 | 0.261 | +0.159 | 27 |
| fr_grigorchuk_n3 | fr | 0.617 | 0.429 | 0.297 | +0.108 | 8 |
| fr_basilica_n2 | fr | 0.774 | 0.333 | 0.437 | -0.003 | 4 |
| fr_gs3_n2 | fr | 0.728 | 0.333 | 0.264 | -0.130 | 9 |
| fr_fg3_n2 | fr | 0.645 | 0.250 | 0.222 | -0.173 | 9 |
| fr_grigorchuk_n2 | fr | 0.774 | 0.333 | 0.250 | -0.191 | 4 |

The atlas reference values are branch q 0.299, automata q 0.282,
Grigorchuk q 0.285, towers q 0.043. The pass checks whether the
new self-similar and pro-p levels land in the same margin regions.

Tables: `q_pass`, `q_pass_summary` in `data/q_pass.sqlite`.
