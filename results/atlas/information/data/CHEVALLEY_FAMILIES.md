# Chevalley-family targets

The natural next targets are the Chevalley families with `q`
fixed and `n` growing: `PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and
the `PSO` families.

## Hypothesis check

| family | H1 | H2 | H3 | H4 | H5 | status |
|---|---|---|---|---|---|---|
| PSL_n(q) | supported, GKKL uniform 7-generator presentation | yes, simple | supported structurally by Feit-Fine q-partitions; word-length defect open | plausible, root element | yes, projective space | candidate |
| PSU_n(q) | plausible, Steinberg presentation | yes, simple | plausible, q-partition structure; word-length defect open | plausible, root element | yes, polar space | candidate |
| PSp_2n(q) | plausible, Steinberg presentation | yes, simple | plausible, q-coloured partitions | plausible, root element | yes, polar space | candidate |
| PSO families | plausible, Steinberg presentation | yes, simple | plausible, q-coloured partitions | plausible, root element | yes, polar space | candidate |
| Suzuki and Ree | unclear, no obvious nested embeddings | yes, simple | plausible | plausible | yes | open |
| alternating A_(d+n-1) | yes, 3-cycle presentation | yes, simple | yes, defect bound | yes, highest-level detection | yes, blocks | certified |

## Literature support

H1 is supported by Guralnick-Kantor-Kassabov-Lubotzky,
*Presentation of finite simple groups: a computational
approach*, JAMS 21 (2008). They give a uniform presentation of
`PSL(n,q)` with 7 generators and 26 relations, independent of
`n` and `q`.

H3 is supported structurally by Feit-Fine and Macdonald. The
number of conjugacy classes of `GL_n(q)` is the coefficient of
`t^n` in

    prod_{i>=1} (1 - t^i)/(1 - q t^i),

and `k(SL_n(q)) ~ q^(n-1)`. The classes are q-coloured
partitions. The remaining check is the word-length defect
relation: a class of word length at most `L` should have defect
at most `C L`.

## PSL class data

| n | q | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 2 | 2 | 6 | 3 | 0.6131 |
| 2 | 3 | 12 | 4 | 0.5579 |
| 2 | 4 | 60 | 5 | 0.3931 |
| 2 | 5 | 60 | 5 | 0.3931 |
| 3 | 2 | 168 | 6 | 0.3497 |
| 3 | 3 | 5616 | 12 | 0.2878 |
| 3 | 4 | 20160 | 10 | 0.2323 |
| 3 | 5 | 372000 | 30 | 0.2652 |
| 4 | 2 | 20160 | 14 | 0.2663 |
| 4 | 3 | 6065280 | 29 | 0.2156 |

The class number grows slowly while the order grows fast. At
`PSL(4,3)` there are 29 classes out of 6,065,280 elements, with
exponent 0.216. This is the class-poor behaviour the construction
needs.

## Status

`PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and the `PSO` families are
candidates. H1 and H3 need verification. The alternating family
remains the only certified one.

The tables are `psl_class_data` and `chevalley_families`.
