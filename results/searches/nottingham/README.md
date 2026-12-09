# Nottingham quotient class numbers

The finite Nottingham quotient of order `p^(t-1)` consists of the
substitutions

    x -> x + a_2 x^2 + ... + a_t x^t

over `F_p`. The package function `NottinghamClassNumber(p,t)` calls the C
kernel `src/nottingham_classes.c`, which encodes elements as base-`p`
coefficient vectors, conjugates by the elementary generators
`e_i(x) = x + x^i`, and counts orbits by breadth-first search.

The class numbers satisfy P. Hall's formula

    k(G) = (p^2-1) n + p^e + (p^2-1)(p-1) a,

where `|G| = p^(2n+e)` and `a` is the abundance. For `p = 3` and order
exponent `T`, the computed values are in `abundance.csv`. Palfy's published
abundance formula covers `T <= 3p+1 = 10`. The values at `T = 11` and
`T = 12` are new.

## Reproduce

From the package root:

```bash
make
gap -q -A results/searches/nottingham/export_nottingham.g
```

The export script prints the class number and abundance for each order
exponent and can be redirected to a CSV file.
