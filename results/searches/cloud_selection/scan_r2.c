/* Two-dimensional central kernel scan.
 *
 * Input (same format as scan_splitting, non-identity classes):
 *   p D K
 *   m_t w_t[0..m_t*D-1]
 *
 * For alpha = (a1,a2) in H^2(Q,F_p)^2, the class C with constraint
 * vectors w splits into p^(2-s_C) classes, where s_C is the rank of
 * the span of the pairs (a1.w, a2.w) in F_p^2.  The identity class of
 * Q contributes p^2 central classes.  The total is
 *
 *   K(alpha) = p^2 + sum_C p^(2-s_C).
 *
 * The scanner finds the minimum over all alpha in F_p^(2D) and prints it.
 *
 * usage: scan_r2 <in> <out>
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXOUT 64

static int p, D, K;
static int *m, **w;

static inline int pw(int e)
{
    int r = 1;
    while (e-- > 0) r *= p;
    return r;
}

static int kernel_class_number(const int *a1, const int *a2)
{
    int total = p * p;   /* the identity class of Q */
    int t, r, j;
    for (t = 0; t < K; t++) {
        int u0 = 0, v0 = 0, first = 1, indep = 0;
        for (r = 0; r < m[t]; r++) {
            int u = 0, v = 0;
            const int *wr = w[t] + (size_t)r * D;
            for (j = 0; j < D; j++) {
                u += a1[j] * wr[j];
                v += a2[j] * wr[j];
            }
            u %= p; v %= p;
            if (u < 0) u += p;
            if (v < 0) v += p;
            if (u || v) {
                if (first) { u0 = u; v0 = v; first = 0; }
                else if ((u0 * v - v0 * u) % p != 0) indep = 1;
            }
        }
        total += pw(2 - (first ? 0 : (indep ? 2 : 1)));
    }
    return total;
}

int main(int argc, char **argv)
{
    FILE *in, *out;
    int t, j, best, icode;
    long N, code;
    int a1[64], a2[64];
    long bestcodes[MAXOUT];
    int nbest = 0;

    if (argc < 3) return 1;
    in = fopen(argv[1], "r");
    if (!in) return 1;
    if (fscanf(in, "%d %d %d", &p, &D, &K) != 3) return 1;
    if (2 * D > 64) return 1;
    m = malloc((size_t)K * sizeof(int));
    w = malloc((size_t)K * sizeof(int *));
    for (t = 0; t < K; t++) {
        if (fscanf(in, "%d", &m[t]) != 1) return 1;
        w[t] = malloc((size_t)m[t] * D * sizeof(int));
        for (j = 0; j < m[t] * D; j++)
            if (fscanf(in, "%d", &w[t][j]) != 1) return 1;
    }
    fclose(in);
    N = 1;
    for (j = 0; j < 2 * D; j++) N *= p;

    best = -1;
    for (code = 0; code < N; code++) {
        long nn = code;
        for (j = 0; j < D; j++) { a1[j] = (int)(nn % p); nn /= p; }
        for (j = 0; j < D; j++) { a2[j] = (int)(nn % p); nn /= p; }
        icode = kernel_class_number(a1, a2);
        if (best < 0 || icode < best) {
            best = icode;
            nbest = 0;
            bestcodes[nbest++] = code;
        } else if (icode == best && nbest < MAXOUT) {
            bestcodes[nbest++] = code;
        }
    }
    out = fopen(argv[2], "w");
    if (!out) return 1;
    fprintf(out, "MINSR2 %d\n", best);
    for (j = 0; j < nbest; j++) fprintf(out, "MINR2 %ld\n", bestcodes[j]);
    fclose(out);
    for (t = 0; t < K; t++) free(w[t]);
    free(w); free(m);
    return 0;
}
