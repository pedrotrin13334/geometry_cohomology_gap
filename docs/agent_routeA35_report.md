# Route A35 report: p-group/Burnside thresholds, multi-prime obstruction, branch/Cover gaps (2026-12-18)

Scope: A-O5 effective `L1'`/`T_*(r,S,d)` rate and A-G5 p-group regular-like level actions. Inputs read: Route A7/A8/A9 reports and the A-O5/A-G5 ledger rows only. No shared docs edited. Only light single-threaded GAP checks on groups of order <= 243 were run. Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## 0. Summary

1. **Attempt 1 (p-group/Burnside thresholds): PROVED + COMPUTATIONAL.** Inverting the ledger p-group order bound gives `ell(P) <= E(b):=min(floor((b+1)/2), 1+floor(log2 b))`, `b=log_p|P|`. It beats RA21 only at `b=2,4`; RA30 `delta(k)` thresholds improve only at `k=1,2` (`b>=3,5` vs `2,4`), with no asymptotic rate gain. Small-group GAP gives exact corrections for `p=2,3` at `k=2` (`b>=7` for p=2, `b>=6` for p=3). No new asymptotic `T_*(r,S,d)` rate.
2. **Attempt 2 (multi-prime/all-actions): PROVED reduction + open inequality.** Let `beta(d)` be minimal `log_2|H|` of a finite solvable group of derived length `d`. For order bits `b_n=O(n^alpha)`, order-bit exclusion of D'-NF at `ell_n ~ c sqrt n` holds iff `beta(d)/d^{2 alpha} -> infinity`. At linear bits (`alpha=1`) the watershed compares `beta(d)` with `d^2`, not with an exponential. Small data: `beta(1..4)=1, log_2 6, log_2 24, log_2 48` (no length 5 up to order 96); `GL(2,3)` of order 48 has length 4, beating the p-group threshold `2^8=256`. Whether `beta(d)=O(d^2)` or `omega(d^2)` is the exact multi-prime obstruction question. Metabelian/uniformly bounded level quotients are excluded trivially (G solvable).
3. **Attempt 3 (structure/Cover reassessment): PROVED obstructions.** Any derived containment `St(m)<=G^(k)` forces `[G:G']<infinity`; hence Basilica (`B/B'~Z^2`) and all infinite-abelianization towers cannot be covered by RA32/RA33-type or A33/A34-style derived containment. Any Cover/rewriting upper bound `ell_n=o(sqrt n)` (in particular RA35's `O(log n)`) contradicts D'-NF; more generally any p-group order bound `log_p|G_n|=2^{o(sqrt n)}` does. Branch/no-linear-Cover towers receive no such upper bound, so the residual A-O5/A-G5 branch gap is genuine.

## 1. Attempt 1: p-group and restricted-Burnside threshold sharpening

### Lemma A35.1 (PROVED, conditional on the ledger p-group order bound)
Let `P` be a finite p-group of derived length `ell`, `b=log_p|P|`. The ledger bound `|P| >= p^{max(2ell-1,2^{ell-1})}` means `max(2ell-1,2^{ell-1})<=b`; thus `ell <= E(b):=min(floor((b+1)/2), 1+floor(log_2 b))` (using `2^{ell-1}<=b` and `2ell-1<=b`).  
Values `b=1..8`: RA21 `1+floor log_2 b = 1,2,2,3,3,3,3,4`; `E(b)=1,1,2,2,3,3,3,4`. So the ledger bound strictly improves RA21 only at `b=2,4`, never asymptotically. If a restricted-Burnside order-bit cap `b<=T_*(r,S,d)` is available, the derived-length cap becomes `ell<=E(T_*)`, changing only if `T_* in {2,4}`. If `T_*` already denotes a derived-length/exponent cap rather than `log_p|P|`, this substitution is vacuous. Audit: the order bound is necessary only; it asserts no existence of extremal groups.

### Lemma A35.2 (PROVED): refined RA30 thresholds
If `(G_n)^{(k)} != 1` (derived length `>=k+1`) in a p-group tower with `b_n=log_p|G_n|`, then `b_n >= max(2k+1,2^k)`. For `k=1,2` this gives `b_n>=3,5` instead of RA30's `2,4`; for `k>=3`, `2^k>=2k+1`, so no change. Hence for linear order bits `b_n<=C n`, `delta(k)>=min{n:b_n>=2^k}` stays exponential `delta(k)>=2^k/C`, with only a constant shift at `k=1,2`.

### Computational certificate A35-C1 (GAP, single-threaded, light; small orders only)
- p=2, orders `2,4,8,16,32,64` (1,2,5,14,51,267 groups): max derived lengths `1,1,2,2,2,2`; every 2-group of order `<=2^6` is metabelian. `Sylow_2(S_8)` has order `2^7=128` and derived length 3. Hence the exact minimum order of a 2-group of derived length 3 is `2^7`: for p=2, `ell>=3` requires `b>=7` (not 5), and `b=5,6` gives `ell<=2` (improving RA21's 3).
- p=3, orders `3,9,27,81,243` (1,1,2,5,15,67 groups): max derived lengths `1,1,2,2,2`. Thus `ell>=3` for p=3 requires `b>=6` (checked to `3^5=243`; not known sharp).
- All groups of order `<=96`: minimal orders by derived length are `ell=1:2`, `ell=2:6`, `ell=3:24`, `ell=4:48`; no group of length `>=5` up to order 96. `GL(2,3)` has order 48 and length 4.
These are **COMPUTATIONAL CERTIFICATES** only (finite order ranges); they sharpen small thresholds but do not affect the asymptotic D'-NF rate.

## 2. Attempt 2: multi-prime and branch gaps reduced to an inequality

### Lemma A35.3 (PROVED reduction): the multi-prime obstruction function
Define `beta(d)=min log_2|H|` over finite solvable groups `H` of derived length at least `d` (minimum attained). For any tower with solvable level quotients `G_n`, `ell(G_n)>=d ==> b_n:=log_2|G_n|>=beta(d)`. RA30 is the trivial `beta(d)>=d`. For p-groups of prime p, `beta_p(d) >= max(2d-1,2^{d-1})/log_2 p` (ledger bound rescaled), exponential in `d`, giving RA30's double-exponential order requirement.

Suppose `b_n<=C n^alpha` for all large n and D'-NF holds at `n_j` with `ell_{n_j}>=c n_j^{1/2}`. With `d=ell_{n_j}`, `n_j<=(d/c)^2`, so `b_{n_j} <= C c^{-2 alpha} d^{2 alpha}`. Therefore:
- if `beta(d)/d^{2 alpha} -> infinity`, no tower with order bits `O(n^alpha)` can satisfy D'-NF (order-bit exclusion, as for p-groups where `beta_p` is exponential and every `alpha` is excluded);
- if `beta(d)=O(d^{2 alpha})` along infinitely many `d`, the order-bit route gives no contradiction at the `sqrt n` D'-NF scale.
For the degree-3 mixed-prime `{2,3}` regime with linear bits (`alpha=1`), the watershed is whether `beta(d)` grows faster or slower than `d^2`. This replaces the exponential p-group criterion, which is far too strong for mixed primes.

Small-group certificate (`A35-C1`): `beta(1..4)=1, 2.585, 4.585, 5.585` (minimal orders `2,6,24,48`; no length-5 group up to order 96). For `d=4`, mixed-prime groups use `5.585` bits vs `8` bits required by the p-group lower bound (`48` vs `256`); `GL(2,3)` witnesses this. This is only a small-`d` gap, not an asymptotic verdict: determining `beta(d)` mod `d^2` is **GOAL/OPEN**. If `beta(d)=O(d^2)`, linear-order multi-prime towers could in principle have `ell_n~sqrt n` and satisfy D'-NF; if `beta(d)=omega(d^2)`, linear order bits alone exclude D'-NF. No counterexample tower is constructed in either direction.

### Lemma A35.4 (PROVED): uniform bounded level derived length
If `ell(G_n)<=K` for all n, then `G^{(K)}<=St_G(n)` for all n, hence `G^{(K)}<=intersection_n St_G(n)=1` by faithfulness; so `G` is solvable of derived length `<=K`. In particular, if all level quotients are metabelian (`K=2`), then `G` is metabelian. Thus metabelian/fixed-derived-length regular-like level actions cannot be D'-NF non-solvable instances; this closes those subcases of A-G5 trivially.

### Branch obstruction (PROVED audit, no new rate)
The RA31 branching inclusions `(K_{n-1})^d <= K_n <= (G_{n-1})^d` preserve derived length bounds (`ell(K_{n-1})<=ell(K_n)<=ell(G_{n-1})`) but do not force an increment per level. The p-group order bound is a lower bound on order given derived length, so huge branching-driven level orders do not imply large `ell_n` (abelian groups of arbitrary order are the trivial model). No new rate for p-group branch/no-CSP towers follows from RA29/RA31 alone; the branch case of A-G5 remains **GOAL**.

## 3. Attempt 3: derived containment, A31/A33/A34, and Cover elimination

### Lemma A35.5 (PROVED obstruction): infinite abelianization beats derived containment
If `St_G(m)<=G^{(k)}` for some finite `m,k` (`k>=1`), then `[G:G^{(k)}]<=[G:St_G(m)]=|G_m|<infinity`, hence `[G:G']<infinity` since `G^{(k)}<=G'`. Contrapositively, if `G/G'` is infinite, no containment `St(m)<=G^{(k)}` (nor any finite-`k` derived-stabilizer containment) holds. In particular Basilica, with `B/B'~Z^2` (literature fact recorded in A9), is excluded from every RA32/RA33-type and every A33/A34-type "binary derived containment" of this form. Weak-branch replacements for Basilica must avoid derived stabilizer containment altogether. Similarly, an A33/A34 result supplying only `(G_n)^{(k)} != 1` or bounded-depth non-containment yields no rate unless it gives a uniform index/level containment as above.

### Lemma A35.6 (PROVED rate dichotomy / Cover reassessment)
Under D'-NF, a non-solvable non-virtually-free tower satisfies `ell_n>=c sqrt n` along an infinite sequence `n_j`.
1. Any upper bound `ell_n<=f(n)` valid for all sufficiently large n with `f(n)=o(sqrt n)` contradicts D'-NF (apply at `n_j`). Thus RA35's linear-Cover consequence `ell(G_n)=O(log n)` is much stronger than needed; any `O(n^{1/2-epsilon})` upper bound suffices.
2. For p-group level quotients, RA30 gives `b_n>=2^{ell_n-1}`, so D'-NF forces `b_n>=2^{c sqrt n-1}` along `n_j`. Any order/rewriting bound `log_p|G_n|<=2^{g(n)}` with `g(n)=o(sqrt n)` (e.g. linear Cover's polynomial-in-`n` bits) contradicts D'-NF. Hence under D'-NF, p-group non-solvable non-VF towers necessarily have level order bits at least `2^{c sqrt n}`; no linear/sub-`sqrt` Cover argument can eliminate them.
3. Branch groups fail linear Cover, and no polynomial/sub-`sqrt` Cover upper bound is available for no-linear-Cover towers; this is precisely the residual A-O5/A-G5 branch gap. A35 does not close it.

### Conditional interaction with recent structure results (PROVED UNDER HYPOTHESES)
- If A33/A34 (or A31 WB-R) supplies for a class `C` a uniform containment `St_G(m)<=G^{(k)}` (or RA32 H1/H2 with fixed `c`), then by RA20/RA32 `G^{(t)}>=St_G(c t)` and `ell_n>=n/c-O(1)`, giving all-level linear `delta(t)=O(t)` and D'-NF on `C`. By Lemma A35.5 such `C` automatically has `[G:G']<infinity`.
- If in addition `C` has p-group level quotients and linear Cover `O(n)`, RA35 gives `ell_n=O(log n)`, contradicting the linear lower bound for infinite towers; hence every infinite tower in `C` with linear Cover must be solvable or virtually free (or one hypothesis must fail). This is a clean conditional elimination branch, not proved for the named groups here.
- A27/A28 CSP interacts only through the known RA33 reduction `K'` finite index + CSP => `St(r)<=K'` => linear `delta`; if CSP is unavailable or `[G:G']` is infinite (Basilica), the reduction stops.

## 4. Adversarial audit and open obligations

1. **No asymptotic rate improvement.** Attempt 1 changes only `b=2,4` and `k=1,2`; for linear-level-order p-group towers the RA30 exponential `delta(k)` lower bound is unchanged. The `p=2,3` `b>=7,6` statements are computational finite-order checks, not general theorems.
2. **Ledger order bound is not sharp.** For p=2 the exact minimum order of derived length 3 is `2^7` (not `2^5`); for p=3 no order-`3^5` group has length 3. Do not read `p^{max(2d-1,2^{d-1})}` as an exact extremal formula; it is a valid necessary lower bound whose converse fails.
3. **`T_*` interpretation caveat.** Lemma A35.1 applies if `T_*` bounds `log_p|G|`; if `T_*` is already an exponent/derived-length bound, the inversion is not applicable. No claim is made about restricted-Burnside constants for unbounded exponent (A-G5 remains open there).
4. **Multi-prime watershed is open.** `beta(d)` is known only through `d=4` (and no `ell=5` up to order 96). `GL(2,3)` proves the p-group exponential threshold is false for mixed primes at `d=4`, but cannot decide `beta(d)=O(d^2)` vs `omega(d^2)` asymptotically. Abstract `beta(d)` bounds also do not by themselves produce a finite-state automaton tower; realization is an extra obligation.
5. **Basilica obstruction is structural.** `[B:B']=infinity` rules out *all* finite-`k` derived-stabilizer containments, not merely RA32 H1; any claimed A33/A34 closure must be checked against this obstruction.
6. **Cover dichotomy is one-sided.** Lemma A35.6 eliminates a tower only when an upper bound `o(sqrt n)` is already proved (or a sub-`sqrt` order bound). It gives no lower bound on Cover or `ell_n` for branch groups; RA35 does not cover no-linear-Cover/branch towers.
7. **No Route A closure.** None of the attempts yields a new proved asymptotic rate for A-O5/A-G5. Concrete remaining targets: (a) determine `beta(d)` mod `d^2` / construct or exclude mixed-prime linear-bit slow-`ell` towers; (b) prove a branch/no-CSP rate outside derived containment (e.g. weak-branch Basilica mechanism); (c) supply a uniform containment for a class `C` not excluded by Lemma A35.5.
