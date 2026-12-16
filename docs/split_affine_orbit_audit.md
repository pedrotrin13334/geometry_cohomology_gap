# Split-extension affine orbit audit (2026-12-16)

Script: `scripts/split_affine_orbit_audit_longrun03.py`  
Output: `output/split_affine_orbit_audit_longrun03.json`

## Extension splitting (GAP)

| example | order G | M (last derived) | quotient Q | complement classes | order H |
|---|---:|---:|---:|---:|---:|
| longrun_03 | 41472 | 64 | 648 | 1 | 648 |
| longrun_04 | 41472 | 64 | 648 | 1 | 648 |
| counterex_03 | 17496 | 729 | 24 | 1 | 24 |
| counterex_11 | 17496 | 729 | 24 | 1 | 24 |

All four monolithic exceptions split over their last derived subgroup; the
extension class in `H^2(Q,M)` vanishes and the complement class is unique.

## Lemma 11: split-extension affine orbit formula

If `G = M ⋊ H` with `M` abelian and quotient `Q ≅ H`, parametrize the
coset `hM` by `m ∈ M` via `h m`. Conjugation by `m' ∈ M` gives

`m' (h m) (m')^{-1} = h ( (φ(h^{-1}) + 1)m' + m )`.

The affine translation subgroup is `T_h = im(φ(h^{-1})+1) ≤ M`, and the
centralizer `C_H(h)` acts linearly on `M/T_h`. Therefore:

`#(G-classes over the Q-class of h) = #(C_H(h)-orbits on M/T_h)`,

and affine orbit sizes are `|T_h|` times the quotient orbit sizes. Hence
`K(G) = Σ_{Q classes [h]} r_h`.

## Exact verification for `longrun_03`

- 14 `Q`-classes, sum `r_h = 37 = K(G)`.
- Orbit count distribution: `{1:3, 2:5, 3:2, 4:3, 6:1}` — exactly matching
  the earlier splitting distribution.
- `T_h` ranks range over `0,2,3,4,5,6`; quotient dimensions `6..0`;
  centralizer orders `6..648`.
- Identity class: `rank T=0`, quotient `M`, `C_H(1)=H` has linear orbits
  `[1,9,27,27]`.
- Three classes have `rank T=6`, `T_h=M`, quotient 0, and one affine orbit
  of size 64 (corresponding to the 8, 72, 72 `Q`-cosets).

## Cohomological meaning and next steps

The `H^2(Q,M)` obstruction vanishes for the monolithic examples, so the
affine splitting is determined by `T_h` and the centralizer action on
`M/T_h`. This is a concrete algebraic formula, but it counts all classes
over a `Q`-class, whereas `B_8` probes only part of each coset. Next steps:

1. Bound `r_h` from `dim(M/T_h)` and `|C_H(h)|` using linear-action
   orbit-count inequalities over `F_2`.
2. Combine the formula with ball-support data and with the branching
   subgroup `K ≤ P` (with `K^A ≤ Im(ψ_stab)`) for `longrun_03`.

## Linear-action orbit bound (Lemma 12)

For a finite group `C` acting linearly on `V=F_2^v`, orbit count satisfies
`r ≥ 1 + ceil((2^v-1)/|C|)` for `v>0` (and `r=1` for `v=0`), because `0`
is fixed and every nonzero orbit has size at most `|C|`. Applying this to
`V=M/T_h` in Lemma 11 gives:

`K(G) ≥ Σ_{Q classes [h]} (1 if M/T_h=0 else 1 + ceil((2^{dim M/T_h}-1)/|C_H(h)|))`.

For `longrun_03` this gives `25 ≤ 37 = K(G)`, so the linear-algebraic
formula already certifies a large total class number, though not yet the
ball-restricted `E_cl(B_8) ≥ 17`.
