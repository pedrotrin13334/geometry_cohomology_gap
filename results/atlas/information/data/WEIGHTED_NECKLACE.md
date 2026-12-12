# Necklace cost model: correction

An earlier script weighted a bead of defect `d` at level `i` by
`i*d` and concluded that the weighted count was subexponential.
That model is wrong.

## Shared shift cost

In the semidirect product, the local word at level `i` is a
conjugate `z^i w z^-i`. A product of beads at levels
`i_1 < ... < i_k` can be written with the shifts nested:

    z^i_1 w_1 z^(i_2-i_1) w_2 ... z^-i_k.

The total `z`-count is `2*i_k`, not the sum of the levels. The
shift cost is shared along a spine.

## Local word length

A class of defect `d` in `A_m` has word length at least `d/2`
and at most `3*d` in the 3-cycle generators. A `3`-cycle has
defect `2` and costs at most three generators. A product of
`d/2` 3-cycles costs at most `3*d`.

## Cost of a necklace

The level constraint is `i >= d-3`, so a bead of defect `d`
can be placed at level `O(d)`. A necklace of total defect `D`
costs `O(D)` in word length, not `O(D^2)`.

## Level-pattern lower bound

Choose a subset of `L` levels from `1..I`, each carrying a
3-cycle. The nested word has `z`-count `2*I` and `L` local
letters, so the word length is `2*I+L`. Distinct subsets give
distinct classes because the level pattern is invariant under
the shift. The number of classes is at least `C(I,L)`.

| I | L | C(I,L) | log2 C(I,L)/I | word length |
|---:|---:|---:|---:|---:|
| 10 | 5 | 252 | 0.798 | 25 |
| 20 | 10 | 184756 | 0.875 | 50 |
| 40 | 20 | 137846528820 | 0.925 | 100 |
| 80 | 40 | 107507208733336176461620 | 0.956 | 200 |

The ratio is near `1`, so the count is exponential in `I`.

## Conclusion

The defect is linear in word length and the necklace count is
exponential in the defect. The tower has exponential conjugacy
growth. The construction is not a Guba-Sapir counterexample.

The table is `weighted_necklace`.
