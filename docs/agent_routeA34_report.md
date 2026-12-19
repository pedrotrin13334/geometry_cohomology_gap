# Route A34 report: plateau-control attempts, `S_n=pi_0(Q_n')`, corrected fibers, and new `n=8` data (2026-12-18)

Scope: A-O3 binary candidates `a3_b6433869c4` (`b`) and `a3_cc0577ec6c` (`cc`).
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL / OPEN**.
No shared docs edited. New files: `scripts/routeA34_checks.g`, this report.
All GAP degree <= 128, single-threaded, `nice -n 10`, short timeout.
## 0. Summary

1. **All-n containment and plateau reduction (PROVED).** Put
   `S_n=pi_0(pi_0(G_n'))=pi_0(Q_n') <= G_{n-2}`. Then
   \[
   S_n\ \ge\ Q_{n-1}'\ \ge\ D_{n-2}'=G_{n-2}'',
   \qquad\text{all }n\ge4.
   \tag{A34-1}
   \]
   Hence `ell(S_n)>=ell_{n-2}-2` and `ell(Q_n)>=ell_{n-2}-1`. This
   recovers A33's one-short bound by a second-section mechanism, but
   does not close the final step `ell(S_n)>=ell_{n-2}-1`.
2. **New `n=8` plateau check (COMPUTATIONAL).** Constructing `Q_8`
   inside degree-128 `G_7` (normal closure of exact commutator section
   words, validated against direct projections for `n=4..7`) gives
   derived logs `[46,39,28,8,0]` (`b`) and `[46,39,26,8,0]` (`cc`).
   Thus `ell(Q_8)=4=ell_6` for both: A32's hypothesis now also holds
   at the plateau index `n=7`, so it is verified at `n=4,5,6,7`.
3. **New second-section and fiber data through `n=8` (COMPUTATIONAL).**
   `S_n` has derived logs `[1,0],[2,0],[5,1,0],[10,5,0],[21,14,4,0]`
   for `n=4..8`, same for both candidates. Its derived lengths
   `1,1,2,2,3` match `ell(D_{n-2})=ell_{n-2}-1` at `n=5..8`.
   Corrected fiber `M_n` has the same logs and derived series through
   `n=8` (extending A33's logs `2,5,10` at `n=5,6,7` to `21` at `n=8`).
4. **Three attempts made; none closes all-n plateau control.** No all-n
   proof of the remaining hypothesis, all-n `ell_n`, or non-solvability
   is claimed. Solvability, all-n `ell_n`, and general D′-NF remain
   **GOAL / OPEN**.
## 1. Attempt 1: plateau control via the second section `S_n`

### 1.1 All-n mechanism (PROVED)

For `n>=4`, `D_n=G_n' <= St_{G_n}(1)`, `Q_n=pi_0(D_n) <= G_{n-1}`.
By A33, `D_{n-1}=G_{n-1}' <= Q_n`. Taking derived subgroups,
`D_{n-1}' <= Q_n'`. The section map `pi_0` on `D_{n-1} <= St_{G_{n-1}}(1)`
is a homomorphism onto `Q_{n-1}=pi_0(D_{n-1})`, so
\[
\pi_0(D_{n-1}')=Q_{n-1}'.
\]
Since `Q_n' <= D_{n-1}` also lies in the root stabilizer, section
projection gives
\[
S_n:=\pi_0(Q_n')=\pi_0(\pi_0(G_n'))\ \ge\ \pi_0(D_{n-1}')=Q_{n-1}'.
\]
Applying A33 at level `n-1` gives `D_{n-2}<=Q_{n-1}`, hence
`D_{n-2}'<=Q_{n-1}'`; this proves (A34-1).
Consequently
\[
\ell(S_n)\ge \ell(G_{n-2}'')=\ell_{n-2}-2,\qquad
\ell(Q_n)\ge 1+\ell(S_n)\ge \ell_{n-2}-1
\tag{A34-2}
\]
for the nonabelian range (`n>=5`; small `n` direct). Since `S_n` is a
quotient of `Q_n'`, (A34-2) cannot improve A33 without an extra layer:
the target `ell_{n-2}` needs `S_n` one derived step higher than the
guaranteed `D_{n-2}'`.

### 1.2 New finite data (COMPUTATIONAL)

GAP construction matches A33's `G_n` and `Q_n` logs for `n=4..7`.
For `n=8`, `Q_8` was built as the normal closure in `G_7` (degree 128)
of the six commutator section words; this normal-closure construction
equals the direct `Q_n=pi_0(D_n)` at every validated `n=4..7`
(same orders/subgroups). Results:

| n | `Q_n` derived logs (`b`) | `Q_n` derived logs (`cc`) | `ell(Q_n)` |
|---|---|---|---|
| 4 | `[4,1,0]` | `[4,1,0]` | 2 |
| 5 | `[7,3,0]` | `[7,3,0]` | 2 |
| 6 | `[13,8,2,0]` | `[13,8,2,0]` | 3 |
| 7 | `[24,18,10,0]` | `[24,18,9,0]` | 3 |
| 8 | `[46,39,28,8,0]` | `[46,39,26,8,0]` | 4 |

`S_n` logs for both candidates: `n=4:[1,0]`, `5:[2,0]`, `6:[5,1,0]`,
`7:[10,5,0]`, `8:[21,14,4,0]`. In particular `S_8` has derived
length 3, equal to `ell(D_6)=3`, so the desired strictness holds at
the new plateau level `n=7` (computational only).

For `b`, a single explicit normal generator was found:
`x=cbAA` (`C^{-1}B^{-1}A^2` in the script's GAP word order) satisfies
`S_n = <<x>>_{G_{n-2}}` exactly at `n=5,6,7,8` (GAP subgroups).
Its sections are `(acBB,abAA)`; no self-similar normal-closure
inclusion giving `ell(S_n)>=ell_{n-2}-1` all `n` was proved.
## 2. Attempt 2: fiber recursion `M_n`, `Q_n/D_{n-1}`, `D_n'`

Let `R_n=Q_n cap St_{G_{n-1}}(1)`, `pi_0(R_n)=Q_{n-1}`, and let
`M_n` be the branch-1 section image of the kernel of `R_n->Q_{n-1}`.
Corrected computations (`n=4..8`) give `M_n` derived logs exactly
equal to `S_n`:
`n=4:[1,0]`, `5:[2,0]`, `6:[5,1,0]`, `7:[10,5,0]`, `8:[21,14,4,0]`
(same for both candidates). Thus `M_n` and `S_n` have equal orders and
derived series at every computed level; equality as subgroups or an
all-n identification was not proved.

The quotient `Q_n/D_{n-1}` is abelian (both containments give
`Q_n' <= D_{n-1}`), but is not cyclic in general: at `n=7` its log
order is `24-22=2` (`b`) and `24-22=2` (`cc`), while `G_{n-1}/Q_n`
has order `2` (`b`) or `4` (`cc`). Hence neither `Q_n` nor `S_n`
reduces to a single-coset formula at all n. For `b` the root-trivial
generator `baCA` has sections `(1,cbAA)`, producing the supported
section observed above; this explains the finite normal generator
`x` but does not give a derived-length lower bound beyond (A34-2).
No all-n recursion for `ell(M_n)`, `ell(D_n')`, or an eventual
plateau was obtained.
## 3. Attempt 3: structure / abelianization / non-solvability

1. **Quotient structure.** A33's relations show `G_{n-1}/Q_n` is
   cyclic generated by the image of `A` with `A=B=C` in the quotient.
   Its order is the order of `A` in that cyclic quotient (`2` for `b`;
   `4` at `cc` `n=5,7`, `2` elsewhere computed). This description is
   compatible with the finite logs but does not bound `ell(Q_n)`.
2. **Abelianization and branching.** A32's conclusions (`G'` not
   regular branch over itself, supported words not in `G'`, `H` not
   regular branch) remain the only infinite obstructions; no new
   branching-over-finite-index argument was found. Identifying `S_n`
   with a single normal generator for `b` does not yield an infinite
   branch subgroup because its sections are unsupported mixed words.
3. **Conditional status.** A32's implication remains: if
   `ell(Q_{n+1})>=ell_{n-1}` all `n>=3`, then `ell_m>=1+floor(m/2)`
   all `m` and the groups are non-solvable. A33 proves this hypothesis
   automatically on growth steps; A34 reduces the plateau case to
   `ell(S_n)>=ell_{n-2}-1` but proves only the one-short bound
   `ell(S_n)>=ell_{n-2}-2`. No solvability/non-solvability proof by
   another route is claimed.
## 4. Adversarial audit

1. (A34-1) uses only A33 containments and homomorphy of the section
   map on root stabilizers; no finite coincidence is used. Indices:
   `S_n=pi_0(Q_n')` lies in `G_{n-2}` because `Q_n'<=D_{n-1}` and A29
   gives `pi_0(St_{G_{n-1}}(1))=G_{n-2}`; small `n` checked directly.
2. All `n=8` statements use degree-128 `G_7` and exact normal closures
   of commutator section words; word closure was validated against
   direct `pi_0(D_n)` at `n=4..7`. They are COMPUTATIONAL, not all-n.
3. `M_n` logs corrected after fixing an off-by-one branch-block size;
   corrected `M_5,M_6,M_7` logs `2,5,10` match A33. Equality of `M_n`
   and `S_n` is only size/derived-series data, not an asserted
   isomorphism or equality.
4. The single-normal-generator statement `S_n=<<cbAA>>` is finite
   (`n=5..8`) and candidate-`b` only; no all-n claim is made.
5. No shared docs edited; only `scripts/routeA34_checks.g` and this
   report were written. Computations single-threaded, degree <=128,
   under two minutes total nice time.
