# Finite kernel ranks and the class-merging density

The rank gradient and the cost are the structural versions of
the class-merging count. The finite kernel

$$N_n=\ker(G_n\to G_{n-1})$$

is the quotient of the level stabilizer at level $n-1$. Its
minimal number of generators $d(N_n)$ is the number of
independent directions in which classes can merge under the
extension. The finite kernel rank density is

$$\rho_n=\frac{d(N_n)-1}{|G_{n-1}|}.$$

The finite kernel is a quotient of the infinite level
stabilizer, so $\rho_n$ is a diagnostic, not the rank
gradient. The Abért-Nikolov rank gradient uses the minimal
number of generators of the infinite level stabilizers.

## Results

| name | n | |G_{n-1}| | |N_n| | rank | abelian | density |
|---|---|---|---|---|---|---|
| auto_001223 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_001223 | 3 | 1296 | 10077696 | 9 | 2,2,2,2,2,2,2,2,2 | 6.173e-03 |
| auto_002498 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_002498 | 3 | 1296 | 10077696 | 9 | 2,2,2,2,2,2,2,2,2 | 6.173e-03 |
| auto_002498 | 4 | 13060694016 | 5.117e+20 | 26 | many factors | 1.914e-09 |
| auto_011953 | 2 | 6 | 108 | 2 | 2,2 | 1.667e-01 |
| auto_011953 | 3 | 648 | 1259712 | 6 | 2,2,2,2,2,2 | 7.716e-03 |
| auto_015357 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_015357 | 3 | 1296 | 1259712 | 6 | 2,2,2,2,2,2 | 3.858e-03 |
| auto_022118 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_022118 | 3 | 1296 | 10077696 | 9 | 2,2,2,2,2,2,2,2,2 | 6.173e-03 |
| auto_025434 | 2 | 6 | 108 | 2 | 2,2 | 1.667e-01 |
| auto_025434 | 3 | 648 | 1259712 | 6 | 2,2,2,2,2,2 | 7.716e-03 |
| auto_039152 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_039152 | 3 | 1296 | 2519424 | 7 | 2,2,2,2,2,2,2 | 4.630e-03 |
| auto_047678 | 2 | 6 | 216 | 3 | 2,2,2 | 3.333e-01 |
| auto_047678 | 3 | 1296 | 2519424 | 7 | 2,2,2,2,2,2,2 | 4.630e-03 |

## The dense group sequence

| n | kernel order | rank | density |
|---|---|---|---|
| 2 | 216 | 3 | 3.333e-01 |
| 3 | 10077696 | 9 | 6.173e-03 |
| 4 | 5.117e+20 | 26 | 1.914e-09 |

The kernel at level 3 is a direct product of nine copies of
$S_3$ (or an index-two subgroup of it for the dense case).
The abelianization is $C_2^9$, and the rank is 9. At level 4
the dense kernel has rank 26 and abelianization $C_2^{26}$.
The density falls by orders of magnitude: from $0.33$ at
level 2 to $6\times10^{-3}$ at level 3 to $2\times10^{-9}$
at level 4.

## Relation to the subexponential class-growth analysis

The earlier analysis counts conjugacy classes at finite levels
and asks for a subexponential bound on the
$\psi$-orbits reachable by words of length at most $R$. The
inputs are the local class bound $k(A_{i+4})=e^{O(\sqrt i)}$,
the finite quotient class exponent $\alpha_n\to0$, and the
missing word length $L(n)$ of a class representative.

The kernel rank density is the algebraic side of the same
orbit count. The extension $G_n\to G_{n-1}$ builds the
classes of $G_n$ from the classes of $N_n$ and the action of
$G_{n-1}$. The outer iota measures the survival and fusion of
the classes. The kernel rank $d(N_n)$ measures the number of
independent merging directions. The q-margin
$\delta=q-\alpha+\iota$ is the finite-level survival margin.
The density $\rho_n$ is the per-element merging cost.

The subexponential class-growth bound needs both inputs. The
distortion $L(n)$ controls how far a class representative can
be. The kernel rank density controls how many classes can
merge under the extension. A small $\rho_n$ means few
independent merging directions per group element, which is
the structural condition behind the subexponential orbit
bound. It does not replace $L(n)$.

The cost of the boundary action is one plus the rank gradient
(Abért-Nikolov). If the rank gradient is small, the cost is
near one and the orbit count is small. The finite kernel
densities decay rapidly, which is consistent with this. But
the finite kernel is a quotient of the infinite level
stabilizer. The true rank gradient needs the minimal number
of generators of the infinite level stabilizers, which is the
next computation.

Tables: `kernel_rank` and `kernel_rank_summary`.
