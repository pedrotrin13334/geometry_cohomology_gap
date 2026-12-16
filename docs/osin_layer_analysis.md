# q-distortion / Osin layer analysis

- Generated (UTC): `2026-12-16T00:47:50.138300+00:00`
- q-distortion input records: 79
- Osin-eligible base candidates (q≤g, positive delta/delta_g, stage1, non-gauge-caution): **35**
- positive delta: 52; positive delta_g: 58; q≤g: 64; stage1: 54; stage2: 0; shallow iota=1 caution: 15

## Osin-eligible base candidates (effective layer)

| name | source | S,A | level | alpha | iota | q | g | delta | delta_g | h_type | margin | eligible |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `0a5720270f67` | typepoor_neighborhood | 3,3 | 3 | 0.426 | 0.421 | 0.517 | 1.060 | 0.511 | 1.055 | 0.330 | 0.107 | True |
| `6167532b1c66` | typepoor_neighborhood | 3,3 | 3 | 0.426 | 0.421 | 0.517 | 1.060 | 0.511 | 1.055 | 0.330 | 0.107 | True |
| `3af54b71de5e` | typepoor_neighborhood | 3,3 | 3 | 0.426 | 0.421 | 0.505 | 0.886 | 0.499 | 0.881 | 0.330 | 0.106 | True |
| `2d2f2bbe3970` | typepoor_neighborhood | 3,3 | 3 | 0.426 | 0.421 | 0.505 | 0.886 | 0.499 | 0.881 | 0.330 | 0.106 | True |
| `5dc7e4fc3c63` | typepoor_neighborhood | 3,3 | 3 | 0.396 | 0.481 | 0.357 | 0.828 | 0.442 | 0.913 | 0.347 | 0.177 | True |
| `80d40de58326` | typepoor_neighborhood | 3,3 | 3 | 0.396 | 0.481 | 0.332 | 0.985 | 0.417 | 1.070 | 0.330 | 0.158 | True |
| `4bfa03464805` | typepoor_neighborhood | 3,3 | 3 | 0.396 | 0.481 | 0.332 | 0.903 | 0.417 | 0.988 | 0.311 | 0.158 | True |
| `f634070f51b4` | typepoor_neighborhood | 3,3 | 3 | 0.465 | 0.444 | 0.377 | 0.865 | 0.356 | 0.845 | 0.361 | 0.105 | True |
| `fd1dcb225003` | typepoor_neighborhood | 3,3 | 3 | 0.396 | 0.481 | 0.238 | 1.179 | 0.322 | 1.263 | 0.347 | 0.159 | True |
| `5307b4a81992` | typepoor_neighborhood | 3,3 | 3 | 0.430 | 0.325 | 0.425 | 1.179 | 0.320 | 1.074 | 0.339 | 0.187 | True |
| `sml_43df4acbcc` | smart_large | 4,3 | 3 | 0.465 | 0.444 | 0.326 | 1.144 | 0.306 | 1.124 | 0.300 | 0.106 | True |
| `269df72b1d78` | typepoor_neighborhood | 3,3 | 3 | 0.465 | 0.444 | 0.281 | 0.918 | 0.260 | 0.898 | 0.321 | 0.105 | True |

The Osin quotient over a prescribed profinite completion preserves
finite level quotients, so finite-level profile/q-distortion coordinates
do not change; the infinite conjugacy-growth collapse requires open
conditions (conjugacy depth lemma, stationary Osin limit, mixing-time
bridge H1, finite presentability of the base). These flags identify
base candidates only, not a proved counterexample.

## Fixed-target Osin ansatz extrapolation probe (GAP)

- candidates: 6; trivial abelianization: 5; no proper low-index subgroup ≤6: 6; size resolved: 0; timeout/unresolved: 6

| name | w | psi(a) | psi(t) | abelian | low≤6 | size | status |
|---|---|---|---|---|---:|---:|---|
| `rep128` | `a*x^2*a^4*x*a^2` | `a*x` | `t*a*t^-1` | `[  ]` | 1 | None | timeout |
| `ext_long_w1` | `a*x^4*a^8*x*a^4` | `a*x` | `t*a*t^-1` | `[  ]` | 1 | None | timeout |
| `ext_long_w2` | `a*x^2*a^4*x*a^2*x*a^2` | `a*x` | `t*a*t^-1` | `[  ]` | 1 | None | timeout |
| `ext_long_w3` | `x*a^4*x^2*a^8` | `a*x` | `t*a*t^-1` | `[  ]` | 1 | None | timeout |
| `ext_a_conj` | `a*x^2*a^4*x*a^2` | `a*x*a^-1` | `t*a*t^-1` | `[ 11 ]` | 1 | None | timeout |
| `ext_t2` | `a*x^2*a^4*x*a^2` | `a*x` | `t*a^2*t^-1` | `[  ]` | 1 | None | timeout |

Caveat: Small GAP probe only; a timeout or absence of small quotients does not prove infinitude or the stationary Osin limit; no counterexample claim is made.

Files: `output/osin_layer_candidates.json/.csv`,
`output/osin_ansatz_extrapolation.json`, `data/` copies.
