# Corrected necklace conclusion: exponential conjugacy growth

The earlier argument treated the necklace count as an upper
bound and placed the singularity at `x=1`. Both moves were
wrong.

## The shift on partitions

The endomorphism `psi` maps a local class at level `i` to level
`i+1` by adding a fixed point. On partitions, it adds a part of
size 1. Removing all the 1s gives the **reduced partition**,
whose size is the defect. The reduced partition is invariant
under `psi`.

## The bijection

A `psi`-orbit is the cyclic shift class of the sequence of
reduced partitions. Conversely, every necklace of reduced
partitions is realized by choosing a high enough starting level
and padding with 1s. So the number of `psi`-orbits equals the
number of necklaces of reduced partitions.

## The count

The number of necklaces of partitions for defect `D=1,...,12`
is

    1, 3, 6, 14, 28, 68, 148, 358, 845, 2061, 5018, 12458.

The last ratio is 2.48. This is exponential growth in the
defect.

## The word-length grading

The defect is linear in word length. A class of defect `d` has
local word length `Theta(d)`: at least `d/2` and at most `3d`
in the 3-cycle generators. The level constraint is `i >= d-3`.
The shift cost along a spine is shared, so beads at levels
`i_1 < ... < i_k` have total `z`-count `2*i_k`, not the sum of
the levels. A necklace of total defect `D` costs `O(D)`.

## Conclusion

The number of necklaces is exponential in the defect, and the
defect is linear in word length. The tower has exponential
conjugacy growth. It is not a Guba-Sapir counterexample.

The earlier weighted-count reopening used a wrong
level-per-defect cost. The corrected cost model is in
`weighted_necklace`.

The table is `necklace_counting`.
