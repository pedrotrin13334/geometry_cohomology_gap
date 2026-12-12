# Matroid class-number formula for index-2^m kernels

For $N=\ker\phi$ with $\phi:S_3^{27}\to C_2^m$ surjective,
the kernel contains $A_3^{27}$ and has index $2^m$. Its class
number is

$$k(N)=\sum_{T\subseteq[27]}2^{|T|+m-2r(T)},$$

where $r(T)$ is the rank of the sign vectors $\phi(e_i)$ for
$i\in T$. This is the rank generating function of the binary
matroid. For $m=1$ it recovers the index-2 formula of C124.

## The sibling, m=9

The general-position matroid maximizes every $r(T)$, so it
minimizes $k(N)$. That gives the rigorous lower bound

$$k(N_4)\ge 14904823581.$$

The corresponding class information is

$$\alpha(N_4)\ge 0.5559.$$

The maximum outer iota is 0.3275. The sibling level-4
sandwich floor is therefore

$$\alpha(G_4)\ge 0.5559-0.3275=0.2284.$$

This replaces the vacuous rank floor $-0.0314$.

The concentrated matroid gives $3.813\times10^{12}$ classes
and a floor of 0.3600, but that is an upper scale, not a
proven upper bound. The exact sibling matroid is not
identified, so the exact class number lies somewhere in
between.

## The dense group, m=1

The $m=1$ formula gives the exact support range of C124:
$k(N_4)\in[3812798742495,7625597484987]$ and a floor in
$[0.2793,0.2939]$.

## Relation to the class-growth analysis

Both level-4 kernels now have positive sandwich floors:
the dense group at least 0.2793 and the sibling at least
0.2284. The sibling's level-4 floor is rigorous but still
below its level-3 floor 0.2628.

The finite-level class-information floors are now positive
for both groups at levels 3 and 4. The next step is the
exact sibling matroid, which would pin the level-4 class
number, and the rank gradient of the infinite level
stabilizers, which is the bridge to the cost and the
orbit-counting bound.

Tables: `matroid_class` and `matroid_class_summary`.
