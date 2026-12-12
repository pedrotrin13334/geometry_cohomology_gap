# The sandwich lower bound from the finite kernel ranks

The class-information sandwich (L8) is

$$\alpha(N)-\iota\le\alpha(G).$$

It was previously unchecked because the kernel class count
$k(N)$ was missing. C121 supplies the finite kernels.

## The dense level-3 check

The dense level-3 kernel is exactly $S_3^9$. Therefore

$$k(N)=3^9=19683,\qquad
\alpha(N)=\frac{\log_2 3^9}{\log_2 6^9}
=\frac{\log_2 3}{\log_2 6}=0.613147.$$

The outer action image is a quotient of $Q$, so
$\iota\le\log_2|Q|/\log_2|G|$. For the dense level-3
extension $Q$ has order 1296 and $G$ has order
13060694016. Thus

$$\iota_{\max}=\frac{\log_2 1296}{\log_2 13060694016}
=0.30769,$$
$$\alpha(N)-\iota_{\max}=0.30546.$$

The exact value is

$$\alpha(G_3)=\frac{\log_2 2530}{\log_2 13060694016}
=0.336411.$$

The lower bound holds. This is the first exact check of the
sandwich lower bound at level 3, and it uses the outer iota
of C119. The atlas action image would have given the weaker
inequality with a gauge-inflated iota.

## The sibling

The 648 sibling's level-3 kernel has order 1259712. Its exact
class number is

$$k(N_3)=3375=15^3.$$

Therefore

$$\alpha(N_3)=\frac{\log_2 3375}{\log_2 1259712}=0.5783.$$

The maximum outer iota is
$\log_2 648/\log_2 816293376=0.3155$. The sandwich floor is

$$0.5783-0.3155=0.2628.$$

This is positive, unlike the vacuous rank bound. The actual
$\alpha(G_3)$ of the sibling is unknown, so this is a floor
and a prediction, not a verification. The dense case remains
the verified inequality.

## Relation to the subexponential class-growth analysis

The sandwich is the quantitative bridge between the
extension kernel and the class information of the level
group. The previous class-growth analysis uses the class
counts $k(G_n)$ and the orbit-counting lemma. The sandwich
gives a lower bound on $\alpha(G_n)$ from the kernel class
count and the outer iota. C121 supplies the kernel ranks,
and for the dense level-3 extension the kernel is a direct
product of $S_3$s, so the class count is exact.

The upper bound side of the sandwich is the quotient
contribution. The lower bound is the part that controls how
many classes survive from the kernel. The outer iota is the
merging term. Together they place the class information of
the level group between the kernel floor and the quotient
ceiling. That is exactly the finite-level input to the
subexponential orbit count.

Tables: `sandwich_check` and `sandwich_check_summary`.
