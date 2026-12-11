# Extension-class bound: search and correction

The search covers every proper nontrivial normal subgroup `K` of
every group of order at most 64. It tests the conjectured bound

`k(E) >= k(Q) k(K) / |A|`

and the corrected orbit-count bound

`k(E) >= ceil(|K|/|A|) + k(Q) - 1`.

| quantity | value |
|---|---|
| extension pairs | 22294 |
| original bound failures | 3027 |
| split failures | 305 |
| split failures with abelian kernel | 305 |
| nonsplit failures | 2722 |
| corrected bound failures | 0 |
| corrected bound equality cases | 48 |

The original bound is false even for split extensions with abelian
kernel. The smallest counterexample is the dihedral group `D10`:
`k(D10) = 4`, `k(C2) = 2`, `k(C5) = 5`, `|A| = 2`, so the old bound
predicts 5 while the true count is 4. The corrected bound gives
`ceil(5/2) + 2 - 1 = 4` and is sharp.

The corrected bound has no failures in the search. The examples are
in `extension_bound_sample`.
