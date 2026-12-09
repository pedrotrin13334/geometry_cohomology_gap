#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int P, T, NP;

static void mul_trunc(const int *A, const int *B, int *C)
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

/* C = A o B, truncated at degree T */
static void compose(const int *A, const int *B, int *C)
{
    int Pw[64], tmp[64], i, k;
    for (k = 0; k <= T; k++) C[k] = B[k];
    for (k = 0; k <= T; k++) Pw[k] = B[k];
    for (i = 2; i <= T; i++) {
        mul_trunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) Pw[k] = tmp[k];
        if (A[i] != 0) {
            for (k = 0; k <= T; k++) C[k] = (C[k] + A[i] * Pw[k]) % P;
        }
    }
}

static void inv_ei(int i, int *inv)
{
    int k, n, d, j;
    for (k = 0; k <= T; k++) inv[k] = 0;
    inv[1] = 1;
    for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
        long long b = 1, coeff;
        for (j = 1; j <= n; j++) b = b * (n * i - j + 1) / j;
        coeff = b / d;
        if (n % 2 == 1) coeff = -coeff;
        inv[d] = (int)(((coeff % P) + P) % P);
    }
}

static void conjugate(const int *f, int i, int *h)
{
    int inv[64], y[64], pw[64], tmp[64], k, j;
    inv_ei(i, inv);
    compose(f, inv, y);
    for (k = 0; k <= T; k++) { h[k] = y[k]; pw[k] = y[k]; }
    for (j = 2; j <= i; j++) {
        mul_trunc(pw, y, tmp);
        for (k = 0; k <= T; k++) pw[k] = tmp[k];
    }
    for (k = 0; k <= T; k++) h[k] = (h[k] + pw[k]) % P;
}

int main(int argc, char **argv)
{
    long long N, idx, orbits;
    unsigned char *visited; int *queue;
    int f[64], h[64], i, k;
    time_t t0;

    if (argc < 3) { fprintf(stderr, "usage: %s p t\n", argv[0]); return 1; }
    P = atoi(argv[1]); T = atoi(argv[2]);
    NP = T + 1;
    N = 1;
    for (i = 0; i < T - 1; i++) N *= P;
    printf("p=%d t=%d order=%lld\n", P, T, N);
    fflush(stdout);

    visited = calloc((size_t)N, 1);
    queue = malloc((size_t)N * sizeof(int));
    if (!visited || !queue) { fprintf(stderr, "out of memory\n"); return 2; }

    t0 = time(NULL);
    orbits = 0;
    for (idx = 0; idx < N; idx++) {
        long long x;
        int head, tail;
        if (visited[idx]) continue;
        orbits++;
        head = 0; tail = 0; queue[tail++] = (int)idx; visited[idx] = 1;
        while (head < tail) {
            int cur = queue[head++];
            long long tmp = cur;
            for (k = 2; k <= T; k++) { f[k] = (int)(tmp % P); tmp /= P; }
            f[0] = f[1] = 0;
            for (i = 2; i <= T; i++) {
                long long e = 0;
                int hh;
                conjugate(f, i, h);
                for (hh = T; hh >= 2; hh--) e = e * P + h[hh];
                if (e < 0 || e >= N) { printf("BAD e=%lld i=%d cur=%d\n", e, i, cur); for(int q=0;q<=T;q++) printf("%d ",h[q]); printf("\n"); abort(); }
                if (tail >= N) { printf("TAIL OVERFLOW tail=%d N=%lld e=%lld\n", tail, N, e); abort(); }
                if (!visited[e]) { visited[e] = 1; queue[tail++] = (int)e; }
            }
            (void)x;
        }
    }
    printf("classes=%lld time_s=%ld\n", orbits, (long)(time(NULL) - t0));
    free(visited); free(queue);
    return 0;
}
