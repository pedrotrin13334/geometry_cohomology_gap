# Branching subgroup audit (2026-12-16)

Script: `scripts/branching_subgroup_audit.py`
Output: `output/branching_subgroup_audit.json`

For the four monolithic atlas examples we searched for a subgroup
`K ≤ P` satisfying `K^A ≤ Im(ψ_stab)`.

| example | `|P|` | `|Im(ψ_stab)|` | index in `P^3` | `K=ker χ` | `|K|` | `K^3 ≤ Im` |
|---|---:|---:|---:|---:|---:|---|
| longrun_03 | 24 | 6912 | 2 | unique nontrivial χ | 12 | verified (1728 tuples) |
| longrun_04 | 24 | 6912 | 2 | unique nontrivial χ | 12 | verified (1728 tuples) |
| counterex_03 | 18 | 2916 | 2 | unique nontrivial χ | 9 | verified (729 tuples) |
| counterex_11 | 18 | 2916 | 2 | unique nontrivial χ | 9 | verified (729 tuples) |

So `Im(ψ_stab)` is an index-2 subgroup of `P^3` in all four monolithic
cases, and the finite-level Fink branching hypothesis holds with a genuine
branching subgroup `K` of index 2 in `P`. The naive full-rank condition
`Im=P^A` fails only by this single `C2` parity constraint.

Next: compute the conjugacy classes of `K` and the word-length realization
of `K`-section tuples inside `B_8`, then run the Fink multiset count using
`K` rather than `P`.

## Follow-up: K-class and ball-realization audit

Script: `scripts/branching_K_class_audit.py`
Output: `output/branching_K_class_audit.json`

| example | `|K|` | K-classes | max K³ word length | K³ in B8 | K-multisets in B8 | P-multisets | actual G3 classes in B8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| longrun_03 | 12 | 4 | 18 | 496/1728 | 19 | 9 | 9 |
| longrun_04 | 12 | 4 | 12 | 650/1728 | 18 | 8 | 9 |
| counterex_03 | 9 | 9 | 24 | 61/729 | 20 | 7 | 7 |
| counterex_11 | 9 | 9 | 24 | 61/729 | 20 | 7 | 7 |

The K-class multiset count is not a valid lower bound for G-classes:
P-conjugation merges K-class tuples substantially, and only a fraction of
K³ fits in B8. The direct finite-level Fink multiset route therefore does
not certify `E_cl(B_8) ≥ 17`; the cohomological/split-extension formula and
ball-support interaction are the stronger algebraic handles.
