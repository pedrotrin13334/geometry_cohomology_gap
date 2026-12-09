# Subgroups and stabilizers of the known self-similar groups

Two tests of the suggestion that a subgroup or subautomaton of a known group
might have slower class growth.

## Subsets of standard generators

For the Grigorchuk, Basilica, and Gupta-Sidki groups, every nonempty subset
of the standard generators was used to generate a subgroup, and the class
numbers of the level images were computed for levels 1 to 4.

The infinite subgroups are the whole group. The proper subgroups generated
by subsets are finite: their level quotient orders stabilize. For example,
in the Grigorchuk group the subset `[2,3,4]` gives orders `1,2,4,4`, and the
subset `[1,2]` gives `2,8,16,16`.

## Stabilizer towers

The level-1 stabilizer of the Grigorchuk tower has orders
`1, 4, 64, 2048, 2097152`, class numbers `1, 4, 25, 86, 1100`, and
exponents `eta = 1, 0.661, 0.356, 0.368`. The density at level 5 is `0.481`.

The level-2 stabilizer has orders `1, 16, 512, 524288`, class numbers
`1, 16, 104, 2168`, and exponents `1, 0.540, 0.438`. The density is `0.583`.

Both stabilizer towers have exponents at or above the full Grigorchuk
tower (`0.33` at levels 4 to 6). Subgroups do not lower the exponent.

Files: `standard_subsets.txt`, `stabilizer_level1.txt`,
`stabilizer_level2.txt`.
