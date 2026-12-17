# Route B25 report: structural all-depth proof of centralizer surjectivity and exact centralizer orders

Date: 2026-12-17. Scope: Route B after Route B24. No shared docs were edited.
New files only:

- `scripts/routeB25_surjectivity_proof_check.py` and `output/routeB25_surjectivity_proof_check.json`
- `scripts/routeB25_audit.py` and `output/routeB25_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. The proof below is algebraic in the alternating
wreath model; the auxiliary checks are finite support checks.

## Main theorem

**Theorem RB91 (PROVED).** In the alternating wreath tower
`W_D = A_{m_D}^{Ω_{D-1}} ⋊ W_{D-1}`, `m_D=D+4`, with
`X_D=(f_0,X_{D-1})` where `f_0` is the local 3-cycle
`a_{m_D}=(0 1 2)` at the base point and identity elsewhere, the restriction
map
\[
\boxed{\ \pi_{D,D-1}:\ C_{W_D}(X_D)\ \twoheadrightarrow\
C_{W_{D-1}}(X_{D-1})\ }
\tag{RB91.1}
\]
is **surjective for every `D>=2`**.

Consequently, with `c(X_{j-1})` the number of cycles of `X_{j-1}` on
`Ω_{j-1}` and `c_1=3`, `c_j=m_j c_{j-1}-2`, the full centralizer orders
satisfy the exact recursion
\[
\boxed{\
|C_{W_D}(X_D)|\ =\ 3\prod_{j=2}^{D}
\frac{3(m_j-3)!}{2}
\left(\frac{m_j!}{2}\right)^{c(X_{j-1})-1},
\qquad m_j=j+4.
\ }
\tag{RB91.2}
\]
This extends the finite verifications at `D=2,3,4,5` (and the `D=6`
kernel-power probe) to all `D`.

## Proof of RB91

### Step 1: Unique maximal cycle of `X_D`

For `D=1`, `X_1=(0 1 2)` on 5 points has one 3-cycle (containing 0) and
two fixed points.

Assume `X_{D-1}` has a unique cycle `C_0` of maximal length `L=3^{D-1}`,
containing 0, and every other cycle has length `<L`. Pass to `X_D`:

- over a top `X_{D-1}`-cycle `C` not containing 0, all local sections are
  identity, so `C` splits into `m_D` cycles of the same length `<L`;
- over `C_0`, the local holonomy is the 3-cycle `a_{m_D}`. Its cycle
  decomposition has one 3-cycle and `m_D-3` fixed points. The lifts over
  `C_0` therefore have lengths `3L` (one cycle) and `L` (`m_D-3` cycles).

Since `3L>L`, `X_D` has a unique cycle of maximal length `3L=3^D`; it
contains point 0 because the local 3-cycle moves 0 through a 3-cycle (after
`L` lower steps the local coordinate advances by `a`, so the orbit length is
`3L`). Induction proves the claim for all `D`.

Auxiliary check: actual cycle decompositions for `D=1..4` give unique
maximal cycles of lengths `3,9,27,81` containing 0, with second-largest
lengths `1,3,9,27`.

### Step 2: Centralizer elements preserve the maximal cycle

Let `q∈C_{W_{D-1}}(X_{D-1})` and view `q` as a permutation on `Ω_{D-1}`
(the lower-tower point set). Since `q` commutes with `X_{D-1}`, it maps
`X_{D-1}`-cycles to `X_{D-1}`-cycles of the same length. As `C_0` is the
unique cycle of maximal length, `q(C_0)=C_0`. On `C_0`, `q` commutes with
the single cycle `X_{D-1}|_{C_0}`, so `q|_{C_0}` is a power
`(X_{D-1}|_{C_0})^k`.

### Step 3: Canonical lift and its commutator support

Take the base-identity lift `h=(1,q)∈W_D`. Let
`c(h)=hX_Dh^{-1}X_D^{-1}∈K_D=A_{m_D}^{Ω}` (its top projection is identity
because `q` commutes with `X_{D-1}`). Writing local sections of `X_D` as
`f_u` (`f_0=a`, `f_u=1` for `u!=0`) and using direct wreath composition:
\[
c(h)_u\ =\ f_{q^{-1}p^{-1}u}\,f_{p^{-1}u}^{-1},
\qquad p=X_{D-1}.
\tag{RB91.3}
\]
Therefore `c(h)_u` can be nonidentity only when
`p^{-1}u=0` or `q^{-1}p^{-1}u=0`, i.e. at
\[
u_1=p(0),\qquad u_2=p(q(0)).
\]
If `q(0)=0`, then `u_1=u_2` and the two factors cancel, so `c(h)=1`.
Otherwise:
\[
c(h)_{u_1}=a^{-1},\qquad c(h)_{u_2}=a,\qquad
c(h)_u=1\ \text{elsewhere}.
\]
Both `u_1` and `u_2` lie on `C_0` because `0,q(0)∈C_0` and `p(C_0)=C_0`.

### Step 4: Coboundary solvability on the maximal cycle

By RB75.1/RB77, `q` has a centralizer lift iff
\[
t:=h^{-1}c(h)^{-1}h\ \in\ \mathrm{im}\,\Phi_{X_D},
\qquad \Phi_{X_D}(s)=sX_Ds^{-1}X_D^{-1}.
\tag{RB91.4}
\]
Conjugation by `h=(1,q)` merely permutes base coordinates by `q^{-1}`;
since `q` preserves `C_0`, `t` is identity outside `C_0` and has at most
two nonidentity entries `a` and `a^{-1}` on `C_0`.

We solve `t=Φ_{X_D}(s)` explicitly. On `C_0`, index positions cyclically so
`p` advances one step and the nonzero twist `f=a` occurs at position 0.
The equation at `u=p(v)` is
\[
t_u=s_u\,f_v\,s_v^{-1}f_v^{-1},
\quad\text{equivalently}\quad
s_u=t_u f_v s_v f_v^{-1}.
\tag{RB91.5}
\]
Take all `t_u,f_v` to lie in the cyclic order-3 group `<a>`. Start with
`s` at one position and propagate (RB91.5). Because `<a>` is abelian,
`s_u = t_u f_v s_v f_v^{-1} = t_u s_v` along the cycle, and the product of
the nonidentity entries of `t` around the cycle is either
`a a^{-1}=1` or `a^{-1}a=1`. Thus the propagation closes consistently and
produces `s_u∈<a>⊂A_{m_D}` (all powers of `a` are even permutations).
On all other `p`-cycles set `s_u=1` (there `t=1` and `f=1`).

This defines a base element `s∈K_D` with `Φ_{X_D}(s)=t`. Hence there is
`k∈K_D` (given by the block values `s_u`) such that
`c(hk)=hΦ(k)h^{-1}c(h)=1`, i.e. the lift `hk` commutes with `X_D`.
Surjectivity (RB91.1) follows. QED.

### Order recursion

The kernel of (RB91.1) is
`K_D^α = C_{K_D}(X_D)`, computed in B20:
\[
|K_D^\alpha|=|C_{A_{m_D}}(a_{m_D})|\,|A_{m_D}|^{c(X_{D-1})-1},
\qquad |C_{A_m}(a_m)|=\frac{3(m-3)!}{2}.
\]
Surjectivity and `|C_{W_1}(X_1)|=3` give (RB91.2). The cycle recurrence
`c_1=3, c_D=m_D c_{D-1}-2` was proved in B20 and verified at D1-4.
Equivalently,
\[
\log|C_{W_D}(X_D)|\ \sim\ \sum_{j=2}^{D}
\bigl(c(X_{j-1})-1\bigr)\log|A_{j+4}|+O(D^2\log D).
\]

## Auxiliary finite checks

`routeB25_surjectivity_proof_check.py` verifies:
1. unique maximal cycles `3,9,27,81` containing 0 for `D=1..4`;
2. the base-cycle lemma: for `L=3,9,27`, all ordered placements of two
   inverse entries `a,a^{-1}` (`12,144,1404` placements) are solved by
   powers of `a`, with zero failures.

All checks pass (`output/routeB25_surjectivity_proof_check.json`).

---

## Consequences and remaining gaps

### Centralizer structure

With RB91, the full centralizer order recursion (RB91.2) is exact for all
`D`. Together with RB77:
\[
K_D^\alpha \cong C_{A_{m_D}}(a_{m_D}) \times
A_{m_D}^{c(X_{D-1})-1},
\qquad
|C_{W_D}(X_D)|=|C_{W_{D-1}}(X_{D-1})|\cdot|K_D^\alpha|.
\]
The short-ball centralizer bound remains
\[
|C_{W_D}(X_D)\cap B_R|
\le 3\prod_{j=2}^{D}|K_j^\alpha\cap B_{2R}|.
\tag{RB91.6}
\]
The new theorem removes the "surjectivity unknown" gap from the
full-centralizer recursion, but does **not** bound the short fixed-kernel
balls `|K_j^α∩B_{2R}|` or the resulting centralizer rate `gamma`.

### B-G2 (RB92, GOAL)

The kernel-girth chain remains
\[
R_{\rm def}(W_{D-1})\le r(W_{D-1})\le g_D\le 2R_D^{\rm inc},
\]
with exact `g_2=3,g_3=5,g_4,g_5,g_6>20`; centralizing-kernel first lengths
satisfy
\[
h_2=3,\quad h_3=9,\quad
h_4\in[21,27],\quad h_5\in[21,81],\quad h_6\in[21,243]
\]
(where `X_j^{3^{j-1}}∈K_j^α` gives the upper bounds).
No asymptotic lower bound on `h_j` or upper bound on
`|K_j^α∩B_{2R}|`, and no superlinear girth proof/counterexample, is
obtained in B25. **GOAL:** prove `D_delta(R)=O(1)`/`o(R)` or construct a
finite-state linear-girth exponential-collision tower.

### B-G1 (RB93, CONDITIONAL / GOAL)

The conditional diagonal class-stabilization criterion remains:
\[
D_f(R)=o(R)\ \Longrightarrow\
f_{W_D}(2D)=c_{2D},\quad f_{W_D}(2D+2)=c_{2D+2}
\ \Longrightarrow\
\frac{f_{W_D}(2D+2)}{f_{W_D}(2D)}\ge 1+c_0>1.
\]
Exact data remain `D_f(8)>4` (`1107<1387`) and `D_f(10)>4`
(`6665<9519`); no finite-state exponential shell counterexample is found.
**GOAL:** prove `D_f(R)=o(R)` or diagonal RB53.2, or construct a
finite-state exponential shell counterexample.

## Status mapping after B25

| Gate | B25 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | All-D surjectivity proved (RB91.1); exact all-D centralizer order product formula RB91.2; cycle uniqueness and base-cycle lemma verified | Bound short fixed-kernel balls `|K_j^α∩B_{2R}|` or `D_delta(R)=O(1)/o(R)`; obtain `gamma<beta/2` |
| B-G2 / kernel fibers | Exact small girths and `h_j` intervals unchanged | Prove superlinear girth/stabilization or finite-state linear-girth exponential collision |
| B-G1 / shell cumulative | Conditional `D_f(R)=o(R)` remains | `D_f(R)=o(R)` / RB53.2 or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Exact all-D centralizer extension and order; kernel/product structure | Uniform moving centralizer/addressing short-ball control remains open |

**Audit conclusion.** RB91.1 is proved by the cycle-uniqueness plus base-cycle
coboundary argument; RB91.2 follows from B20's exact kernel size and
surjectivity. Auxiliary finite checks for D1-4 and L=3,9,27 all pass
(`output/routeB25_audit.json`). No result closes B-G1, B-G2, B-G4, T, or
F8.
