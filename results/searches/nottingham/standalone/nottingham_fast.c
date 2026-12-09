/* Optimized Nottingham class enumerator.
 *
 * The arithmetic and the move set are identical to nottingham_omp.c.
 * Two changes cut the per-element cost:
 *
 * 1. The powers of the fixed series INV[i] = (x + x^i)^{-1} are
 *    precomputed once (POW[i][k] = INV[i]^k).  The old compose()
 *    recomputed the powers of INV[i] on every single call.
 *
 * 2. The move computes h = y + y^i.  The reference obtains y^i with
 *    i-1 truncated multiplications; binary exponentiation needs only
 *    O(log i), removing the inner power loop.
 *
 * Neither change alters the result.  Validate with
 *   ./nottingham_fast --test 9      (compares every conjugate)
 *   ./nottingham_fast 3 11          (classes=185)
 *   ./nottingham_fast 3 12          (classes=219)
 *   ./nottingham_fast 3 13          (classes=273)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>

#define MAXT 64

static int P, T;
static int INV[MAXT + 1][MAXT + 1];
static int POW[MAXT + 1][MAXT + 1][MAXT + 1];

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

static inline int submod(int a, int b)
{
    int d = a - b;
    if (P == 3) {
        if (d < 0) d += 3;
        if (d < 0) d += 3;
    } else {
        d %= P;
        if (d < 0) d += P;
    }
    return d;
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

/* Reference implementation, used only by the --test mode. */
static void compose_ref(const int *A, const int *B, int *C)
{
    int Pw[MAXT + 1], tmp[MAXT + 1];
    int i, k;
    for (k = 0; k <= T; k++) C[k] = B[k];
    for (k = 0; k <= T; k++) Pw[k] = B[k];
    for (i = 2; i <= T; i++) {
        mul_trunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) Pw[k] = tmp[k];
        if (A[i] != 0)
            for (k = 0; k <= T; k++) C[k] = addmod(C[k], A[i] * Pw[k]);
    }
}

static void conjugate_ref(const int *f, int i, int *h)
{
    int y[MAXT + 1], pw[MAXT + 1], tmp[MAXT + 1];
    int k, j;
    compose_ref(f, INV[i], y);
    for (k = 0; k <= T; k++) { h[k] = y[k]; pw[k] = y[k]; }
    for (j = 2; j <= i; j++) {
        mul_trunc(pw, y, tmp);
        for (k = 0; k <= T; k++) pw[k] = tmp[k];
    }
    for (k = 0; k <= T; k++) h[k] = addmod(h[k], pw[k]);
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

static void precompute_powers(void)
{
    int i, k, d;
    for (i = 2; i <= T; i++) {
        for (d = 0; d <= T; d++) POW[i][1][d] = INV[i][d];
        for (k = 2; k <= T; k++)
            mul_trunc(POW[i][k - 1], INV[i], POW[i][k]);
    }
}

/* y = f o INV[i].  The coefficient f[1] is implicit 1, matching
 * compose_ref, which seeds C with B. */
static void compose_fast(const int *f, int i, int *y)
{
    int k, d;
    for (d = 0; d <= T; d++) y[d] = POW[i][1][d];
    for (k = 2; k <= T; k++) {
        int a = f[k];
        if (!a) continue;
        for (d = 0; d <= T; d++) {
            int b = POW[i][k][d];
            if (b) y[d] = addmod(y[d], a * b);
        }
    }
}

static void pow_series(const int *y, int e, int *out)
{
    int base[MAXT + 1], tmp[MAXT + 1];
    int d;
    for (d = 0; d <= T; d++) { base[d] = y[d]; out[d] = 0; }
    out[0] = 1;
    while (e > 0) {
        if (e & 1) {
            mul_trunc(out, base, tmp);
            for (d = 0; d <= T; d++) out[d] = tmp[d];
        }
        e >>= 1;
        if (e) {
            mul_trunc(base, base, tmp);
            for (d = 0; d <= T; d++) base[d] = tmp[d];
        }
    }
}

/* h = y + y^i, the conjugation move by e_i.  The reference computes
 * y^i by i-1 multiplications; binary exponentiation needs O(log i). */
static void move_sum(const int *y, int i, int *h)
{
    int yp[MAXT + 1];
    int k;
    pow_series(y, i, yp);
    for (k = 0; k <= T; k++) h[k] = addmod(y[k], yp[k]);
}

int main(int argc, char **argv)
{
    long long N, orbits;
    unsigned char *visited;
    int *queue;
    int i, k;
    time_t t0;

    if (argc < 3) { fprintf(stderr, "usage: %s p t\n", argv[0]); return 1; }
    if (strcmp(argv[1], "--test") == 0) {
        long long N, cur, checks = 0, bad = 0;
        int gi, k;
        P = 3; T = atoi(argv[2]);
        precompute_inverses();
        precompute_powers();
        N = 1;
        for (gi = 0; gi < T - 1; gi++) N *= P;
        for (cur = 0; cur < N; cur++) {
            int f[MAXT + 1], h1[MAXT + 1], h2[MAXT + 1], y[MAXT + 1];
            long long tmp = cur;
            for (k = 2; k <= T; k++) { f[k] = (int)(tmp % P); tmp /= P; }
            f[0] = 0; f[1] = 0;
            for (gi = 2; gi <= T; gi++) {
                compose_fast(f, gi, y);
                move_sum(y, gi, h1);                conjugate_ref(f, gi, h2);
                checks++;
                for (k = 0; k <= T; k++) {
                    if (h1[k] != h2[k]) { bad++; break; }
                }
            }
        }
        printf("test T=%d checks=%lld mismatches=%lld\n", T, checks, bad);
        return bad ? 1 : 0;
    }
    P = atoi(argv[1]); T = atoi(argv[2]);
    N = 1;
    for (i = 0; i < T - 1; i++) N *= P;
    printf("p=%d t=%d order=%lld\n", P, T, N); fflush(stdout);

    precompute_inverses();
    precompute_powers();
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
            #pragma omp parallel for schedule(dynamic, 32) private(i, k)
            for (long long qi = start; qi < end; qi++) {
                int f[MAXT + 1], h[MAXT + 1], y[MAXT + 1];
                int cur = queue[qi];
                long long tmp = cur;
                for (k = 2; k <= T; k++) { f[k] = (int)(tmp % P); tmp /= P; }
                f[0] = 0; f[1] = 0;
                for (i = 2; i <= T; i++) {
                    long long e = 0;
                    int hh;
                    compose_fast(f, i, y);
                    move_sum(y, i, h);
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
