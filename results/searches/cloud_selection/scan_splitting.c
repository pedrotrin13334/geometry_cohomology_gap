/* Splitting-set scan over F_p^D with excess strata.
 *
 * Usage: scan_splitting <in> <out> <emax>
 *
 * Input:  p D K
 *         m_t  w_t[0..m_t*D-1]   (one line per nonidentity class t)
 * Output:
 *         MINS <S>
 *         EXCESS <e> COUNT <n>
 *         MIN <e> <code>         (up to 64 per excess, evenly spread)
 *
 * A class t is in S when every constraint w_t[r] satisfies a.w_t[r]=0.
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXOUT 256

static int p, D, K, EMAX;
static int *m, **w;
static long N = 1;

static int countS(long code)
{
    int a[64], t, r, j, val, good, S;
    long nn = code;
    for (j = 0; j < D; j++) { a[j] = (int)(nn % p); nn /= p; }
    S = 0;
    for (t = 0; t < K; t++) {
        good = 0;
        for (r = 0; r < m[t]; r++) {
            val = 0;
            for (j = 0; j < D; j++) val += a[j] * w[t][r * D + j];
            if (val % p != 0) { good = 1; break; }
        }
        if (!good) S++;
    }
    return S;
}

int main(int argc, char **argv)
{
    FILE *in, *out;
    int bestS, e, t, r, j;
    long *counts, code;
    int *collected;

    if (argc < 4) return 1;
    EMAX = atoi(argv[3]);
    if (EMAX < 0) EMAX = 0;
    in = fopen(argv[1], "r");
    if (!in) return 1;
    if (fscanf(in, "%d %d %d", &p, &D, &K) != 3) return 1;
    m = malloc((size_t)K * sizeof(int));
    w = malloc((size_t)K * sizeof(int *));
    for (t = 0; t < K; t++) {
        if (fscanf(in, "%d", &m[t]) != 1) return 1;
        w[t] = malloc((size_t)m[t] * D * sizeof(int));
        for (j = 0; j < m[t] * D; j++)
            if (fscanf(in, "%d", &w[t][j]) != 1) return 1;
    }
    fclose(in);
    for (j = 0; j < D; j++) N *= p;
    counts = calloc((size_t)EMAX + 1, sizeof(long));

    bestS = K + 1;
    for (code = 0; code < N; code++) {
        int S = countS(code);
        if (S < bestS) bestS = S;
    }
    for (code = 0; code < N; code++) {
        int S = countS(code);
        if (S >= bestS && S <= bestS + EMAX) counts[S - bestS]++;
    }

    out = fopen(argv[2], "w");
    if (!out) return 1;
    fprintf(out, "MINS %d\n", bestS);
    for (e = 0; e <= EMAX; e++) {
        long nout, target, seen, idx;
        if (counts[e] == 0) { fprintf(out, "EXCESS %d COUNT 0\n", e); continue; }
        fprintf(out, "EXCESS %d COUNT %ld\n", e, counts[e]);
        nout = counts[e] < MAXOUT ? counts[e] : MAXOUT;
        collected = calloc((size_t)nout, sizeof(int));
        seen = 0; idx = 0; target = 0;
        for (code = 0; code < N && seen < nout; code++) {
            int S = countS(code);
            if (S == bestS + e) {
                if (seen == 0 && idx == 0) {
                    fprintf(out, "MIN %d %ld\n", e, code); seen++;
                } else if (idx == (counts[e] * (seen + 1)) / nout - 1) {
                    fprintf(out, "MIN %d %ld\n", e, code); seen++;
                }
                idx++;
            }
        }
        free(collected);
    }
    fclose(out);
    free(m); free(w); free(counts);
    return 0;
}
