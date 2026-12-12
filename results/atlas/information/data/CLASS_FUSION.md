# Class-fusion entropy of the 648 sibling

The level groups have exact class numbers
$$k(G_1)=3,\qquad k(G_2)=17,\qquad k(G_3)=702.$$
The restriction maps $\pi_n:\mathrm{Cl}(G_n)\to
\mathrm{Cl}(G_{n-1})$ make the class tower. The class
information
$$\alpha_n=\frac{\log_2 k(G_n)}{\log_2|G_n|}$$
falls:
$$\alpha_1=0.6131,\qquad \alpha_2=0.4376,\qquad
\alpha_3=0.3194.$$
The level-3 value is new. The earlier probes recorded the
level-3 class number as out of reach. Direct GAP
`ConjugacyClasses` returns 702, and the class sizes sum to
$|G_3|=816293376$.

## The fusion channel

For a random element of $G_n$, let $C_n$ be its class.
The class at level $n$ determines the class at level
$n-1$, so the chain is a channel. Its information content is
$$H(C_1)=1.459,\qquad H(C_2)=3.446,\qquad
H(C_3)=6.872\ \text{bits}.$$
The added information is
$$H(C_2\mid C_1)=1.987,\qquad
H(C_3\mid C_2)=3.426\ \text{bits}.$$
The added bits grow, but much more slowly than the log
index: the normalized rates are 0.294 and 0.169.

## The fusion is coherent

The 702 classes of $G_3$ map onto the 17 classes of $G_2$
with fiber sizes between 3 and 196. One parent class
receives 196 of the 702 classes, 28 percent. The fusion is
far from uniform: the uniform-over-classes conditional
entropy is 3.317 bits, while the weighted conditional
entropy is 3.426 bits. The tower is not a product of
independent class choices. A large part of the class
information is inherited from the parent, and the added
rate relative to the log index falls.

| level | $k(G_n)$ | $\alpha_n$ | $H(C_n)$ | added | uniform | fibers |
|---|---|---|---|---|---|---|
| 1 | 3 | 0.6131 | 1.459 | -- | -- | -- |
| 2 | 17 | 0.4376 | 3.446 | 1.987 | 1.496 | 3--7 |
| 3 | 702 | 0.3194 | 6.872 | 3.426 | 3.317 | 3--196 |

## The bridge

The finite-level $\alpha_n$ is a leaf normalization. The
infinite object is the fusion channel. A word of length $R$
has a class portrait at every depth. If $N_n(R)$ is the
number of portraits at depth $n$ reachable by words of
length at most $R$, then the class count is bounded by
$$c_G(R)\le \min_n\left\{k(G_n)\,N_n(R)\right\}.$$
The first factor is the leaf count at depth $n$. The
second is the support-label count of L5. The depth $n(R)$
at which words of length $R$ can act is the distortion
problem L2.

The fusion channel suggests a sharper bound. If the class
distribution is concentrated, the effective number of
classes is $2^{H(C_n)}$ rather than $k(G_n)$. The data show
the concentration: $H(C_n)$ is well below $\log_2 k(G_n)$
and the added rate falls. But an average entropy does not
control the tail, and the number of classes counts the
tail. A concentration theorem, or a max-fiber bound
compatible across levels, is the missing quantitative
piece.

The data give the leaf count and the fusion entropy, and
show that the tower is coherent rather than product-like.
They do not yet give $N_n(R)$ or $n(R)$, so subexponential
conjugacy growth is not proved.

The structural counterpart is the section-coherence
cocycle. The finite merging schemes must agree on overlaps
to pass to the infinite group. The fusion matrix is the
shadow of that cocycle at the level of class counts. A
nonzero coherence class is the obstruction that the earlier
constructions kept hitting.

Tables: `class_fusion`, `class_fusion_matrix` and
`class_fusion_summary`.
