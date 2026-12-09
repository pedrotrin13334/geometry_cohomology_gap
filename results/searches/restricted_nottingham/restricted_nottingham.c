/* Restricted Nottingham quotients
 *
 *   N_p^{(k)}(t) = { x -> x + sum_{i <= t, i = 1 mod k} a_i x^i }
 *
 * The subgroup is closed under composition because every increment
 * j-1 is divisible by k.  Elements are encoded as base-p vectors over
 * the allowed degrees.  Conjugation by the elementary generators
 * e_i(x) = x + x^i, for allowed i, is computed with truncated power
 * series.  Orbits are counted by breadth-first search.
 *
 * Standalone program: restricted_nottingham p t k
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_T 200

static int P, T;

static void MulTrunc(const int *A, const int *B, int *C)
{
    int i, j;
    for (i = 0; i <= T; i++) C[i] = 0;
    for (i = 0; i <= T; i++) {
        if (A[i] == 0) continue;
        for (j = 0; i + j <= T; j++) {
            if (B[j] == 0) continue;
            C[i + j] = (C[i + j] + A[i] * B[j]) % P;
        }
    }
}

static void Compose(const int *A, const int *B, int *C)
{
    int Pw[MAX_T + 1], tmp[MAX_T + 1];
    int i, k;
    for (k = 0; k <= T; k++) { C[k] = B[k]; Pw[k] = B[k]; }
    for (i = 2; i <= T; i++) {
        MulTrunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) Pw[k] = tmp[k];
        if (A[i] != 0) {
            for (k = 0; k <= T; k++) C[k] = (C[k] + A[i] * Pw[k]) % P;
        }
    }
}

static void InverseGenerator(int i, int *inv)
{
    int k, n, d, j;
    for (k = 0; k <= T; k++) inv[k] = 0;
    inv[1] = 1;
    for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
        long long binom = 1;
        long long coeff;
        for (j = 1; j <= n; j++) binom = binom * (n * i - j + 1) / j;
        coeff = binom / d;
        if (n % 2 == 1) coeff = -coeff;
        inv[d] = (int)(((coeff % P) + P) % P);
    }
}

static void Conjugate(const int *f, int i, int *h)
{
    int inv[MAX_T + 1], y[MAX_T + 1];
    int pw[MAX_T + 1], tmp[MAX_T + 1];
    int k, j;
    InverseGenerator(i, inv);
    Compose(f, inv, y);
    for (k = 0; k <= T; k++) { h[k] = y[k]; pw[k] = y[k]; }
    for (j = 2; j <= i; j++) {
        MulTrunc(pw, y, tmp);
        for (k = 0; k <= T; k++) pw[k] = tmp[k];
    }
    for (k = 0; k <= T; k++) h[k] = (h[k] + pw[k]) % P;
}

int main(int argc, char **argv)
{
    int p, t, mod, i, j, k;
    int allowed[MAX_T + 1], na = 0;
    unsigned long long N, idx, orbits, limit;
    unsigned int *queue;
    unsigned char *visited;
    int f[MAX_T + 1], h[MAX_T + 1];

    if (argc != 4) {
        fprintf(stderr, "usage: %s p t k\n", argv[0]);
        return 1;
    }
    p = atoi(argv[1]);
    t = atoi(argv[2]);
    mod = atoi(argv[3]);
    if (p < 2 || t < 2 || t > MAX_T || mod < 1) return 1;

    P = p;
    T = t;
    for (i = 2; i <= t; i++) {
        if ((i - 1) % mod == 0) allowed[na++] = i;
    }
    printf("p=%d t=%d k=%d allowed=%d", p, t, mod, na);
    for (i = 0; i < na; i++) printf(" %d", allowed[i]);
    printf("\n");

    N = 1;
    limit = 400000000ULL;
    for (i = 0; i < na; i++) {
        N *= (unsigned long long)p;
        if (N > limit) {
            printf("order exceeds limit: p^%d\n", na);
            return 0;
        }
    }

    visited = calloc((size_t)N, 1);
    queue = malloc((size_t)N * sizeof(unsigned int));
    if (!visited || !queue) {
        fprintf(stderr, "out of memory\n");
        return 1;
    }

    orbits = 0;
    for (idx = 0; idx < N; idx++) {
        unsigned long long head, tail;
        if (visited[idx]) continue;
        orbits++;
        head = 0;
        tail = 1;
        queue[0] = (unsigned int)idx;
        visited[idx] = 1;
        while (head < tail) {
            unsigned int cur = queue[head++];
            unsigned long long tmp = cur;
            for (k = 0; k <= T; k++) f[k] = 0;
            for (j = 0; j < na; j++) {
                f[allowed[j]] = (int)(tmp % P);
                tmp /= P;
            }
            for (j = 0; j < na; j++) {
                unsigned long long e = 0;
                int hh;
                Conjugate(f, allowed[j], h);
                for (hh = na - 1; hh >= 0; hh--) e = e * P + h[allowed[hh]];
                if (!visited[e]) {
                    visited[e] = 1;
                    queue[tail++] = (unsigned int)e;
                }
            }
        }
    }

    printf("classes=%llu order=%llu\n", orbits, N);
    free(visited);
    free(queue);
    return 0;
}
