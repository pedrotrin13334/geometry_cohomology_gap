# Route B2 Report: inverse-fiber transfer, ball-local lifting multiplicity, and residual-loss bounds

Date: 2026-12-17
Scope: Route B gap-filling fork. This report adds deterministic finite-group lemmas
RB10–RB15 (all **PROVED**) and CPU diagnostics separating the remaining Route B
targets (radius growth, typical-fiber T, uniform tower lifting cost, local
centralizer/addressing control). No shared docs were edited.

Status labels used:
- **PROVED**: complete proof given here, finite-group algebra/counting only.
- **COMPUTATIONAL/EMPIRICAL**: finite atlas data / diagnostics.
- **OPEN / CONJECTURE**: target needing a new uniform bound.

---

## RB10 — Inverse-fiber transfer identity (PROVED)

Let \(B\) be a finite set and let \(\mathrm{Inv}:B\to\mathcal I\) be any map.
For \(y\in\mathrm{Inv}(B)\) put
\[
F(y)=\bigl|\{x\in B:\mathrm{Inv}(x)=y\}\bigr|.
\]
Then
\[
\boxed{\ \#\mathrm{Inv}(B)=\sum_{x\in B}\frac{1}{F(\mathrm{Inv}(x))}
      =|B|\,\mathbb E\!\left[\frac1{F(\mathrm{Inv}(X))}\right]\ }
\tag{RB10.1}
\]
for \(X\) uniform on \(B\).

**Proof.** On each nonempty fiber \(y\), every point contributes \(1/F(y)\), and
there are \(F(y)\) points, so the fiber contributes \(1\). Summing over
\(\mathrm{Inv}(B)\) gives \(\#\mathrm{Inv}(B)\). The expectation form is the
definition of the average. \(\square\)

If \(\mathrm{Inv}\) is a class function on a finite group action on \(B\)
(constant on conjugacy classes), then distinct invariant values are unions of
disjoint conjugacy classes, so
\[
E_{\mathrm{cl}}^{G}(B)\ \ge\ \#\mathrm{Inv}(B)
   =|B|\,\mathbb E[1/F(\mathrm{Inv}(X))].
\tag{RB10.2}
\]
If moreover \(\mathrm{Inv}\) separates conjugacy classes met by \(B\), equality holds
in (RB10.2).

### Cumulative threshold corollary (PROVED)

Let \(P>0\), let \(a_P\) be the fraction of points of \(B\) lying in fibers of
size \(\le P\), and let \(M\ge\max_y F(y)\). Then
\[
\#\mathrm{Inv}(B)\ \ge\ a_P\frac{|B|}{P}+(1-a_P)\frac{|B|}{M}.
\tag{RB10.3}
\]
More generally, if \(0=P_0<P_1<\cdots<P_s=P_{s+1}=\infty\) and \(w_j\) is the
number of points in fibers with \(P_{j-1}<F\le P_j\), with all finite tail
fibers bounded by \(M\), then
\[
\#\mathrm{Inv}(B)\ \ge\ \sum_{j:P_j<\infty}\frac{w_j}{P_j}
   +\max\!\left(\mathbf 1_{w_{s+1}>0},\,\frac{w_{s+1}}{M}\right).
\tag{RB10.4}
\]
**Proof.** In bin \(j\), \(w_j=\sum_{y\in\text{bin }j}F(y)\le P_j\cdot\#\{y\text{ in bin }j\}\).
For the tail, every nonempty fiber contributes at least \(1\), and at most \(M\)
points per fiber gives the \(w_{s+1}/M\) refinement; take the larger of the two
valid tail bounds. \(\square\)

This is deterministic and replaces the single-threshold density argument of
typical-fiber T by the exact inverse expectation (RB10.1). It does not prove a
lower bound on the expectation; that remains the analytical target.

---

## RB11 — Ball-local lifting multiplicity bound (PROVED)

Let \(\pi:G\to Q\) be a surjection of finite groups with kernel
\(K=\ker\pi\), and let \(B\subseteq G\) be finite. For a conjugacy class
\(D\in\mathrm{Cl}(Q)\) met by \(\pi(B)\), define
\[
b_D=\bigl|B\cap\pi^{-1}(D)\bigr|,\qquad
t_D=\#\{C\in\mathrm{Cl}(G): C\cap B\ne\varnothing,\ C\subseteq \pi^{-1}(D)\}.
\]
Then
\[
\boxed{\ t_D\le \min\bigl(|K|,\,b_D\bigr)\ }
\tag{RB11.1}
\]
and consequently
\[
\boxed{\ f_G(B)\ \le\ \sum_{D\in\mathrm{Cl}(Q),\ D\cap\pi(B)\ne\varnothing}
          \min\bigl(|K|,b_D\bigr)
        \ \le\ \min\bigl(|K|\,f_Q(\pi B),\,|B|\bigr).\ }
\tag{RB11.2}
\]
Equivalently, with
\(L_{\pi}(B)=\max_D\min(|K|,b_D)\) (max over \(Q\)-classes met by \(\pi(B)\)),
\[
f_G(B)\le L_{\pi}(B)\,f_Q(\pi B).
\tag{RB11.3}
\]

**Proof.** \(t_D\le b_D\): choose one ball point from each of the \(t_D\)
distinct \(G\)-classes; they are distinct elements of \(B\cap\pi^{-1}(D)\).

\(t_D\le |K|\): fix \(q\in D\) and \(x\in G\) with \(\pi(x)=q\). Any
\(y\in G\) with \(\pi(y)\in D\) satisfies
\(\pi(y)=h\pi(x)h^{-1}\) for some \(h\in Q\). Lift \(h\) to
\(\tilde h\in G\). Then \(\tilde h^{-1}y\tilde h\) has the same projection as
\(x\), hence equals \(xk\) for some \(k\in K\). Thus every \(G\)-class lying
over \(D\) is represented among \(\{xk:k\in K\}\), giving at most \(|K|\)
classes. This proves (RB11.1).

Summing (RB11.1) over the \(f_Q(\pi B)\) classes met by \(\pi(B)\) gives the
first inequality in (RB11.2). Also \(\sum_D b_D=|B|\), so each summand
\(\min(|K|,b_D)\le b_D\) gives the second inequality. Finally
\(\sum_D\min(|K|,b_D)\le L_\pi(B)\cdot\#\{D\}=L_\pi(B)f_Q(\pi B)\), proving
(RB11.3). \(\square\)

Note the contrast with the transfer lower bound
\(f_G(B)\ge f_Q(\pi(B))\): RB11 controls the *upper* overcount from lifting
quotient classes to a covering group. \(L_\pi(B)\) is the exact ball-local
lifting multiplicity quantity; the open Route B problem is to control it
uniformly along the tower.

---

## RB12 — Tower product sandwich (PROVED)

Let
\[
G=G_0\xrightarrow{\pi_1}G_1\xrightarrow{\pi_2}\cdots
 \xrightarrow{\pi_s}G_s
\]
be finite surjections with kernels \(K_i\). Let \(B_0=B\subseteq G_0\) be finite
and \(B_i=\pi_i(B_{i-1})\) (equal to the image of \(B_0\) in \(G_i\)). Put
\[
L_i=\max_{D\in\mathrm{Cl}(G_i),\ D\cap B_i\ne\varnothing}
      \min\Bigl(|K_i|,\ |B_{i-1}\cap\pi_i^{-1}(D)|\Bigr).
\]
Then
\[
\boxed{\ f_{G_s}(B_s)\ \le\ f_{G_0}(B_0)\ \le\
       \left(\prod_{i=1}^{s}L_i\right) f_{G_s}(B_s),
  \qquad L_i\le |K_i|.\ }
\tag{RB12.1}
\]
**Proof.** The left inequality is iterated quotient transfer
\(f_{G_i}(B_i)\le f_{G_{i-1}}(B_{i-1})\). The right inequality is iterated
(RB11.3), noting that the base of step \(i\) is the finite set \(B_{i-1}\) and
its image is \(B_i\). \(\square\)

Thus a proof of subexponential class growth at a finite quotient, together with
a subexponential bound \(\prod_i L_i=e^{o(R)}\) at the relevant ball radius,
would pull the lower bound to the top group. It isolates the exact per-level
quantity missing from Route B.

---

## RB13 — Exact inverse-fiber criterion for typical-fiber T (PROVED identity)

Let \(G\) be finite, \(B_R\) a finite ball, and \(\mathrm{Inv}\) a class
function on \(G\) that separates the conjugacy classes met by \(B_R\). Let
\(F_R(y)=|\{x\in B_R:\mathrm{Inv}(x)=y\}|\). Then
\[
f_G(R)=\#\mathrm{Inv}(B_R)=|B_R|\,\mathbb E_{X\in B_R}[1/F_R(\mathrm{Inv}(X))],
\tag{RB13.1}
\]
and with \(\beta_R=\log|B_R|/R\),
\[
\frac1R\log f_G(R)
   =\beta_R+\frac1R\log\mathbb E[1/F_R(\mathrm{Inv}(X))].
\tag{RB13.2}
\]
Consequently \(f_G(R)\ge e^{cR}\) is equivalent to
\[
\mathbb E[1/F_R(\mathrm{Inv}(X))]\ \ge\ e^{-(\beta_R-c)R}.
\tag{RB13.3}
\]
**Proof.** Immediate from RB10.1 and equality in RB10.2. \(\square\)

This makes precise what typical-fiber T must supply. The density condition
"fraction \(1-e^{-\delta R}\) of points have fiber size \(\le P\)" is a
sufficient condition via RB10.3; it is not the unique mechanism. Diagnostics
below compare exact inverse expectation with the T bounds.

---

## RB14 — Residual-loss fiber identity and centralizer formula (PROVED)

Retain \(\pi:G\to Q\), \(K=\ker\pi\), \(g\in G\), and write
\(D=[\pi(g)]_Q\). Then:
1. For every \(q\in D\),
   \[
   \bigl|[g]_G\cap\pi^{-1}(q)\bigr|
      =\bigl|[g]_G\cap gK\bigr|
      =r_g,
   \tag{RB14.1}
   \]
   independent of \(q\). Here
   \[
   r_g=\bigl[\pi^{-1}(C_Q(\pi g)):C_G(g)\bigr]
       =|K|\,\frac{|C_Q(\pi g)|}{|C_G(g)|}
       \le |K|.
   \tag{RB14.2}
   \]
2. \(r_g\) is the residual-loss factor of conjugation over the quotient; if
   \(Z=\operatorname{im}(C_G(g)\to C_Q(\pi g))\), then
   \[
   r_g=\frac{|K|}{|K\cap C_G(g)|}\cdot |C_Q(\pi g):Z|.
   \tag{RB14.3}
   \]
**Proof.** Conjugating by an element \(h\in G\) with
\(\pi(hgh^{-1})=q\) maps \([g]_G\cap\pi^{-1}(\pi g)\) bijectively onto
\([g]_G\cap\pi^{-1}(q)\). For \(z\in[g]_G\),
\(\pi(z)=\pi(g)\iff z\in gK\), proving (RB14.1).
The set of \(z=hgh^{-1}\in[g]_G\) with \(\pi(z)=\pi(g)\) corresponds to cosets
\(hC_G(g)\) with \(\pi(h)\in C_Q(\pi g)\), i.e. \(h\in H:=\pi^{-1}(C_Q(\pi g))\).
Since \(C_G(g)\le H\), the count is \([H:C_G(g)]\). Taking orders gives
\(|H|=|K||C_Q(\pi g)|\), hence (RB14.2). Intersecting with \(K\) gives (RB14.3).
The bound \(r_g\le|K|\) also follows from
\([g]_G\cap gK\subseteq gK\). \(\square\)

This recovers the cloud residual-loss identity as a uniform statement over the
whole quotient class \(D\).

---

## RB15 — Length-graded ball residual-loss/addressing bound (PROVED)

Retain the setup of RB14. For a ball \(B_R\subseteq G\), define
\[
m_g(R)=\bigl|[g]_G\cap B_R\bigr|,\qquad
n_R(q)=\bigl|B_R\cap\pi^{-1}(q)\bigr|,
\]
and let \(\mathcal Q_R(g)=D\cap\pi(B_R)\) be the quotient points in \(D\) reached
by the projected ball. Then
\[
\boxed{\
m_g(R)\ \le\ \sum_{q\in\mathcal Q_R(g)}
       \min\bigl(r_g,\ n_R(q)\bigr)
\ \le\ |\mathcal Q_R(g)|\cdot r_g.\ }
\tag{RB15.1}
\]
Moreover, writing \(d_R(g)=|\mathcal Q_R(g)|\),
\[
m_g(R)\le \min\bigl(d_R(g)\,r_g,\ |B_R|\bigr),
\tag{RB15.2}
\]
and
\[
r_g=\frac{|K|}{|K\cap C_G(g)|}\cdot |C_Q(\pi g):\operatorname{im}C_G(g)|.
\tag{RB15.3}
\]
**Proof.** Every \(x\in[g]_G\cap B_R\) has \(q=\pi(x)\in D\cap\pi(B_R)\).
For fixed \(q\), the number of such \(x\) is at most the total number of class
points over \(q\), namely \(r_g\) by (RB14.1), and at most the total number of
ball points over \(q\), namely \(n_R(q)\). Summing gives (RB15.1);
(3) is (RB14.3). \(\square\)

Interpretation: \(d_R(g)\) is the **projected-ball addressing count** (how many
quotient points of the class are reached within radius \(R\)), \(n_R(q)\) is the
**ball local fiber multiplicity**, and \(r_g\) is the **class residual-loss
factor**. This is a rigorous length-graded replacement for the informal
addressing-cost/length-graded residual-loss discussion. Uniform control of
these quantities along the tower remains open.

---

## Computational diagnostics

Script: `scripts/routeB2_fiber_transfer_checks.py`
Output: `output/routeB2_fiber_transfer_checks.json`

It reads `results/atlas/alt_D4_fiber_histogram.json` and
`output/routeBC_transfer_checks.json` (no atlas writes). Key D4 values
(complete exact invariant at depth 4, so RB10/RB13 are exact):

| R | ball | exact invariants | E[1/F] | max fiber | mass<=8 | mass<=16 | mass<=32 | ball/M | T32 lower |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 161 | 37 | 0.2298 | 14 | 0.80 | 1.00 | 1.00 | 11.50 | 5.03 |
| 5 | 485 | 79 | 0.1629 | 28 | 0.56 | 0.94 | 1.00 | 17.32 | 15.16 |
| 6 | 1457 | 187 | 0.1283 | 44 | 0.51 | 0.83 | 0.97 | 33.11 | 45.16* |
| 7 | 4373 | 443 | 0.1013 | 86 | 0.51 | 0.70 | 0.90 | 50.85 | 128.08* |
| 8 | 13121 | 1107 | 0.08437 | 152 | 0.48 | 0.61 | 0.80 | 86.32 | 345.29* |

(*bounds computed from rounded mass fractions; diagnostic. `ball/M` is the
crude RB10 bound \(|B|/M\); `T32 lower` is the RB10.3 threshold-32 bound.) At R8 the exact
inverse-fiber count is 1107, versus the threshold-64 bound 196.2 from the
recorded T diagnostic (actual/bound \(=5.64\)), the threshold-32 bound 345.3
(ratio 3.21), and the crude max-fiber bound 86.3 (ratio 12.8). Thus the
inverse-fiber identity is much tighter than single-threshold T on this range,
but these are finite-size diagnostics, not a rate proof.

Radius-growth table diagnostics (`routeBC_transfer_checks.json`): recorded
2-step exact class ratios for level 2 range \(2.67\)–\(6.0\), level 3
\(3.7\)–\(10.0\), level 4 \(3.7\)–\(10.0\), levels 5–6 \(3.9\)–\(10.0\);
cycle ratios minimum \(2.6\) (level 2) and \(3.0\)–\(3.33\) at higher levels.
**Important:** the recorded pairs only go up to radius 8 (level 4, \(6\to8\));
they do not yet tabulate the target radii \(2m\to2m+2\) for \(m\ge2\) (e.g.
level 4 target \(8\to10\), level 3 target \(6\to8\)), so these numbers are
empirical support only and prove no radius-growth lemma.

Fixed-R tower ratios \(f_{W_{m+1}}(B_R)/f_{W_m}(B_R)\) recorded for levels
2–6 and R<=8 range from 1.0 to 2.31 (exact invariants) in the JSON; this is
growth of quotient class counts, not the lifting multiplicity \(L_R\) of RB11
(which is an upper control quantity and is not determined by those ratios).

---

## Mapping to the Route B gaps

| Route B gap | New rigorous content | Still open |
|---|---|---|
| Radius-growth \(f_{W_m}(2m+2)\ge p f_{W_m}(2m)\) | none proved; exact tabulated diagnostics only | prove the 2-step class growth at target radii |
| Typical-fiber lemma T | RB10 exact fiber identity, RB10.3/10.4 cumulative bounds, RB13 exact criterion | prove inverse-expectation/density bound along tower |
| Ball-local lifting multiplicity \(L_R\) | RB11 exact finite bound and \(L_\pi(B)\); RB12 tower product sandwich | show tower product \(L_i\) is subexponential/controlled on non-finite window |
| Length-graded residual loss / addressing cost | RB14 uniform residual fiber identity; RB15 exact length-graded bound in terms of \(d_R(g), n_R(q), r_g\) | uniform control/density of addressing counts and centralizer drops |
| Local centralizer genericity/density product | RB14.3/RB15.3 exact factor formula for \(r_g\) | prove the density product along tower |

No heuristic is promoted to a theorem. All statements labelled **PROVED**
(RB10, RB11, RB12, RB13 identity, RB14, RB15) are finite deterministic
counting/algebra results; the remaining bullets are open.
