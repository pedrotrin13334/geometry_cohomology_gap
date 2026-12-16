# Geometric-group-theory audit (2026-12-16)

Script: `scripts/geometric_ball_audit_longrun03.py`
JSON: `output/geometric_ball_audit_longrun03.json`

## Ball isoperimetry and conjugation saturation for `longrun_03`

Level-3 Cayley graph with symmetric generator set:

| R | |B_R| | edge-boundary fraction | vertex-boundary fraction | |Sat_1(B_R)| | Sat / |B_R| | classes met |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 0.556 | 3.000 | 22 | 3.667 | 4 |
| 2 | 24 | 0.486 | 2.583 | 86 | 3.583 | 8 |
| 3 | 86 | 0.465 | 2.233 | 290 | 3.372 | 12 |
| 4 | 278 | 0.432 | 1.964 | 860 | 3.094 | 18 |
| 5 | 824 | 0.407 | 1.585 | 2257 | 2.739 | 24 |
| 6 | 2130 | 0.354 | 1.198 | 5095 | 2.392 | 32 |
| 7 | 4681 | 0.293 | 0.881 | 9790 | 2.091 | 33 |
| 8 | 8803 | 0.234 | 0.652 | 16180 | 1.838 | 36 |
| 9 | 14542 | 0.187 | 0.469 | 23459 | 1.613 | 36 |
| 10 | 21360 | 0.139 | 0.319 | 30292 | 1.418 | 37 |

`Sat_1(B_R)` is the union of generator-conjugates `s B_R s^{-1}`. The basic
containment `Sat_1(B_R) ⊂ B_{R+2}` was verified for all `R ≤ 8` (and
`|B_{10}|=21360`). The fraction of conjugation-generator edges staying
inside `B_8` is `0.805`.

Interpretation: `B_8` still has a substantial Cayley boundary (edge fraction
0.234), and its conjugation saturation is moderate relative to `B_{10}`.
The two-graph containment alone is too loose for a class-count bound, but it
provides the geometric audit values needed for testing such inequalities.

## Geometric-group-theory papers checked

- E. Fink, *Conjugacy Growth and Conjugacy Width of Certain Branch Groups*
  (2014): for a finitely generated regular branch group acting on a
  `d`-regular rooted tree, conjugacy growth `f(n)` satisfies
  `(1/p(n)) 2^{n^σ} ≼ f(n)` with `p` degree `≤ 2(d-1)`, `0 < σ < 1`
  (sharper for the Grigorchuk group). This is a section/branching lower
  bound on ball conjugacy growth for infinite branch groups; it is the
  closest method template, not a direct finite-level `E_cl(B_8) ≥ 17`
  theorem.
- Self-similar/Sushchansky p-group growth inequalities
  `γ_G(n) ≼ (γ_P(n))^{|X|^k}` control word growth via sections, not
  conjugacy-class splitting.
- Varopoulos / Coulhon–Saloff-Coste isoperimetric-profile inequality
  `|∂A| ≥ |A|/(2 r(2|A|))` relates ball growth to boundary size; it gives
  boundary lower bounds from growth, not class support.
- *Conjugacy Class Growth in Virtually Abelian Groups* (arXiv:2309.06144)
  uses quasi-isometry ball transport inequalities; virtually abelian groups
  are already eliminated by the abelian theorem.

No published result directly yields the finite-level bound; the section
recursion of Fink/Brieussel remains the most promising geometric-group-
theory import.
