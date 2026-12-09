/* Flexible-generator variant of nottingham_omp.
 *
 * usage: ./nottingham_gen p t "2,3,4"
 *
 * Conjugates by the listed elementary generators only.  With the full
 * list 2..t the result equals nottingham_omp.  Used to search for a
 * small conjugating set that reproduces the class partition.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>

#define MAXT 64

static int P, T;
static int INV[MAXT + 1][MAXT + 1];
static int GENS[MAXT + 1], NGENS;

static inline int addmod(int a, int b)
{
    int s = a + b;
    if (P == 3) {
        if (s >= 3) s -= 3;
        if (s >= 3) s -= 3;
    } else {
        s %= P;
    }
    return s;
}

static void mul_trunc(const int *A, const int *B, int *C)
{
    int i, j;
    for (i = 0; i <= T; i++) C[i] = 0;
    for (i = 0; i <= T; i++) {
        if (A[i] == 0) continue;
        for (j = 0; i + j <= T; j++) {
            if (B[j] == 0) continue;
            C[i + j] = addmod(C[i + j], A[i] * B[j]);
        }
    }
}

static void compose(const int *A, const int *B, int *C)
{
    int Pw[MAXT + 1], tmp[MAXT + 1];
    int i, k;
    for (k = 0; k <= T; k++) C[k] = B[k];
    for (k = 0; k <= T; k++) Pw[k] = B[k];
    for (i = 2; i <= T; i++) {
        mul_trunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) Pw[k] = tmp[k];
        if (A[i] != 0) {
            for (k = 0; k <= T; k++) C[k] = addmod(C[k], A[i] * Pw[k]);
        }
    }
}

static void precompute_inverses(void)
{
    int i, k, n, d, j;
    for (i = 2; i <= T; i++) {
        for (k = 0; k <= T; k++) INV[i][k] = 0;
        INV[i][1] = 1;
        for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
            long long b = 1, coeff;
            for (j = 1; j <= n; j++) b = b * (n * i - j + 1) / j;
            coeff = b / d;
            if (n % 2 == 1) coeff = -coeff;
            INV[i][d] = (int)(((coeff % P) + P) % P);
        }
    }
}

static void conjugate(const int *f, int i, int *h)
{
    int y[MAXT + 1], pw[MAXT + 1], tmp[MAXT + 1];
    int k, j;
    compose(f, INV[i], y);
    for (k = 0; k <= T; k++) { h[k] = y[k]; pw[k] = y[k]; }
    for (j = 2; j <= i; j++) {
        mul_trunc(pw, y, tmp);
        for (k = 0; k <= T; k++) pw[k] = tmp[k];
    }
    for (k = 0; k <= T; k++) h[k] = addmod(h[k], pw[k]);
}

static int parse_gens(const char *s)
{
    int n = 0;
    const char *p = s;
    while (*p && n < MAXT) {
        while (*p == ',' || *p == ' ') p++;
        if (*p >= '2' && *p <= '9') {
            int v = 0;
            while (*p >= '0' && *p <= '9') { v = v * 10 + (*p - '0'); p++; }
            if (v <= T) GENS[n++] = v;
        } else if (*p) {
            p++;
        }
    }
    return n;
}

int main(int argc, char **argv)
{
    long long N, orbits;
    unsigned char *visited;
    int *queue;
    int i, k, gi;
    time_t t0;

    if (argc < 4) { fprintf(stderr, "usage: %s p t \"2,3,4\"\n", argv[0]); return 1; }
    P = atoi(argv[1]); T = atoi(argv[2]);
    NGENS = parse_gens(argv[3]);
    if (NGENS == 0) { fprintf(stderr, "no generators\n"); return 1; }
    N = 1;
    for (i = 0; i < T - 1; i++) N *= P;
    printf("p=%d t=%d order=%lld gens=", P, T, N);
    for (gi = 0; gi < NGENS; gi++) printf("%s%d", gi ? "," : "", GENS[gi]);
    printf("\n"); fflush(stdout);

    precompute_inverses();
    visited = calloc((size_t)N, 1);
    queue = malloc((size_t)N * sizeof(int));
    if (!visited || !queue) { fprintf(stderr, "out of memory\n"); return 2; }

    t0 = time(NULL);
    orbits = 0;
    for (long long root = 0; root < N; root++) {
        long long head, tail;
        if (__atomic_test_and_set(&visited[root], __ATOMIC_RELAXED)) continue;
        orbits++;
        head = 0; tail = 1; queue[0] = (int)root;
        while (head < tail) {
            long long start = head, end = tail;
            head = end;
            #pragma omp parallel for schedule(dynamic, 32)
            for (long long qi = start; qi < end; qi++) {
                int f[MAXT + 1], h[MAXT + 1];
                int cur = queue[qi];
                long long tmp = cur;
                for (k = 2; k <= T; k++) { f[k] = (int)(tmp % P); tmp /= P; }
                f[0] = 0; f[1] = 0;
                for (gi = 0; gi < NGENS; gi++) {
                    long long e = 0;
                    int hh;
                    conjugate(f, GENS[gi], h);
                    for (hh = T; hh >= 2; hh--) e = e * P + h[hh];
                    if (!__atomic_test_and_set(&visited[e], __ATOMIC_RELAXED)) {
                        long long pos = __sync_fetch_and_add(&tail, 1);
                        queue[pos] = (int)e;
                    }
                }
            }
        }
    }
    printf("classes=%lld time_s=%ld threads=%d\n", orbits, (long)(time(NULL) - t0),
           omp_get_max_threads());
    free(visited); free(queue);
    return 0;
}
