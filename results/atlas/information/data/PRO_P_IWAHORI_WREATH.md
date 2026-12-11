# Pro-p Iwahori wreath experiment

The top group is the pro-p model

`I_m = <u,l,t>` in `GL_2(Z/p^m)`, with `u = [[1,1],[0,1]]`,
`l = [[1,0],[p,1]]` and `t = [[1+p,0],[0,1]]`.

It is a p-subgroup of the preimage of the upper unitriangular
matrices. It acts on the projective line `P^1(Z/p^m)`, which has
`p^(m-1)(p+1)` points. The base is `UT_3(F_p)`, and the class number
is computed by the Burnside profile formula with the pc presentation
of `I_m` and the projective-line permutations.

| p | m | degree | top order | top classes | k(UT_3 wr I_m) | alpha |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 6 | 32 | 14 | 8900 | 0.5704 |
| 2 | 3 | 12 | 256 | 40 | 16573900 | 0.5451 |
| 3 | 2 | 12 | 243 | 51 | 116634272931 | 0.5657 |
| 3 | 3 | 36 | 19683 | 531 | 127212677091948399380896322435291811 | 0.6289 |

The pro-p Iwahori top is class-rich. For `p=2` the exponent is
0.570 at `m=2` and 0.545 at `m=3`. For `p=3` it is 0.566 at `m=2`
and 0.629 at `m=3`. There is no decay toward zero.

The symmetric top is the only variant that decays. For `p=2`,
`UT_3 wr S_n` falls from 0.617 at `n=2` to 0.262 at `n=12`.
The pro-p Iwahori is larger than the Sylow p-subgroup, but its
projective-line action still does not fuse the decorations enough.
The class exponent has a positive limit.

The first option fails for the class-poor goal, just as the Sylow
top did. The next option is a pro-p branch group as the top, which
has a much richer self-similar action than the projective-line model.
