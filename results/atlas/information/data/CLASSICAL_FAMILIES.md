# Classical Chevalley families

The four classical families share the same proof route.

| family | root system | embedding | H2 | H3 | H4 | H5 | status |
|---|---|---|---|---|---|---|---|
| PSL_n(q) | A_(n-1) | adds one simple root | simple | q-partition, defect at most 2L | root element | projective space | not proved, necklace step fails |
| PSU_n(q) | ^2A_(n-1) | adds one or two roots | simple for large n | q-partition, defect at most 2L | root element | polar space | not proved, necklace step fails |
| PSp_2n(q) | C_n | adds one simple root | simple for n >= 2 | q-partition, defect at most 2L | root element | polar space | not proved, necklace step fails |
| PSO_n(q) | B_n or D_n | adds one or two roots | simple for large n | q-partition, defect at most 2L | root element | polar space | not proved, necklace step fails |

H1 is the Curtis-Tits presentation in every case. The embedding
adds a bounded number of simple roots: one for `PSL` and `PSp`,
one or two for `PSU` and `PSO`.

H3 is uniform. Each root or torus generator acts on a
2-dimensional subspace, so it changes the q-partition defect by
at most 2. A word of length `L` has defect at most `2L`, and the
number of q-coloured partitions of defect at most `2L` is
`e^(O(sqrt L))`.

## Status

Each of `PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and `PSO_n(q)`,
with `q` fixed and `n` growing, has the finite-presentation and
defect structure. The Guba-Sapir counterexample claim is false:
the shared-shift cost makes the defect linear in word length
and the necklace count exponential.

The higher transitivity on the projective or polar space does
not remove the positional freedom of the necklace.

The table is `classical_families`.
