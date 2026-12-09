/* Single-pass splitting-set scan over F_p^D.
 *
 * Same interface and output as scan_splitting.c:
 *
 *   scan_splitting2 <in> <out> <emax>
 *
 * Input:  p D K
 *         m_t  w_t[0..m_t*D-1]     (one line per class t)
 * Output: MINS <S>
 *         EXCESS <e> COUNT <n>
 *         MIN <e> <code>           (up to 64 per excess, evenly spread)
 *
 * The original kernel evaluates the split count three times per cocycle.
 * This version stores S once per cocycle in a uint16 array, using an
 * odometer over the ternary digits, then reads the stored values for the
 * stratum counts and the sampled minimal codes.  Same results, one
 * evaluation pass instead of three.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXOUT 100000

static int p, D, K, EMAX;
static int *m, **w;

static inline int countS(const int *a)
{
    int t, r, j;
    int S = 0;
    for (t = 0; t < K; t++) {
        int mt = m[t], good = 0;
        const int *wt = w[t];
        for (r = 0; r < mt; r++) {
            const int *wr = wt + (size_t)r * D;
            int val = 0;
            for (j = 0; j < D; j++) val += a[j] * wr[j];
            if (val % p != 0) { good = 1; break; }
        }
        if (!good) S++;
    }
    return S;
}

int main(int argc, char **argv)
{
    FILE *in, *out;
    int t, r, j, bestS, e;
    long N = 1, code;
    int a[64];
    uint16_t *Sv;
    long *counts;

    if (argc < 4) return 1;
    EMAX = atoi(argv[3]);
    if (EMAX < 0) EMAX = 0;
    in = fopen(argv[1], "r");
    if (!in) return 1;
    if (fscanf(in, "%d %d %d", &p, &D, &K) != 3) return 1;
    if (D > 64) { fclose(in); return 1; }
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
    Sv = malloc((size_t)N * sizeof(uint16_t));
    if (!Sv) return 1;
    for (j = 0; j < D; j++) a[j] = 0;
    bestS = K + 1;
    for (code = 0; code < N; code++) {
        int S = countS(a);
        Sv[code] = (uint16_t)S;
        if (S < bestS) bestS = S;
        for (j = 0; j < D; j++) {
            if (++a[j] < p) break;
            a[j] = 0;
        }
    }
    counts = calloc((size_t)EMAX + 1, sizeof(long));
    for (code = 0; code < N; code++) {
        int S = Sv[code];
        if (S >= bestS && S <= bestS + EMAX) counts[S - bestS]++;
    }
    out = fopen(argv[2], "w");
    if (!out) return 1;
    fprintf(out, "MINS %d\n", bestS);
    for (e = 0; e <= EMAX; e++) {
        long nout, seen, idx, target;
        if (counts[e] == 0) {
            fprintf(out, "EXCESS %d COUNT 0\n", e);
            continue;
        }
        fprintf(out, "EXCESS %d COUNT %ld\n", e, counts[e]);
        nout = counts[e] < MAXOUT ? counts[e] : MAXOUT;
        seen = 0; idx = 0;
        for (code = 0; code < N && seen < nout; code++) {
            if (Sv[code] == bestS + e) {
                target = (counts[e] * (seen + 1)) / nout - 1;
                if (idx == 0 || idx == target) {
                    fprintf(out, "MIN %d %ld\n", e, code);
                    seen++;
                }
                idx++;
            }
        }
    }
    fclose(out);
    free(Sv); free(counts);
    for (t = 0; t < K; t++) free(w[t]);
    free(w); free(m);
    return 0;
}
