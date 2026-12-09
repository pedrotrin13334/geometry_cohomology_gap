/* Specialized p=2 Nottingham class enumerator.
 *
 * Over F_2 a truncated series f(x) = x + a_2 x^2 + ... + a_T x^T is a
 * single 64-bit mask: bit k is a_k, bit 1 is always 1.  Multiplication
 * of polynomials is XOR of shifted masks, and composition is a short
 * loop over the set bits.  This replaces the generic int-array
 * arithmetic of nottingham_omp.c.
 *
 * The move set and the group law are identical to nottingham_omp.c:
 * conjugation by e_i(x) = x + x^i sends f to
 *
 *     e_i o f o e_i^{-1} = y + y^i,   y = f o e_i^{-1}.
 *
 * The inverse e_i^{-1} is precomputed with the same Fuss-Catalan
 * formula used by the generic program, reduced mod 2.
 *
 * usage: ./nottingham_p2 t        (order 2^(t-1))
 *        ./nottingham_p2 t p      (plain output, p = t)
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>

#define MAXT 62

static int T;
static uint64_t MASK;
static uint64_t INVB[MAXT + 1];
static uint64_t PWB[MAXT + 1][MAXT + 1];

static inline uint64_t mul2(uint64_t A, uint64_t B)
{
    uint64_t C = 0;
    uint64_t a = A;
    while (a) {
        int i = __builtin_ctzll(a);
        a &= a - 1;
        C ^= (B << i);
    }
    return C & MASK;
}

static uint64_t pw2(uint64_t y, int e)
{
    uint64_t out = 1;
    uint64_t base = y;
    while (e) {
        if (e & 1) out = mul2(out, base);
        e >>= 1;
        if (e) base = mul2(base, base);
    }
    return out;
}

static void precompute(void)
{
    int i, k, n, d, j;
    for (i = 2; i <= T; i++) {
        INVB[i] = 1ULL << 1;   /* the leading term x */
        for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
            long long b = 1, coeff;
            for (j = 1; j <= n; j++) b = b * (n * i - j + 1) / j;
            coeff = b / d;
            if (n % 2) coeff = -coeff;
            if (coeff & 1) INVB[i] |= (1ULL << d);
        }
    }
    for (i = 2; i <= T; i++) {
        PWB[i][1] = INVB[i];
        for (k = 2; k <= T; k++) PWB[i][k] = mul2(PWB[i][k - 1], INVB[i]);
    }
}

/* Conjugation by e_i. */
static inline uint64_t conj2(uint64_t f, int i)
{
    uint64_t y = 0, a = f;
    while (a) {
        int k = __builtin_ctzll(a);
        a &= a - 1;
        y ^= PWB[i][k];
    }
    return y ^ pw2(y, i);
}

int main(int argc, char **argv)
{
    uint64_t N, orbits;
    uint64_t *visited;
    uint32_t *queue;
    int plain = 0;
    time_t t0;

    if (argc < 2) { fprintf(stderr, "usage: %s t\n", argv[0]); return 1; }
    T = atoi(argv[1]);
    if (argc > 2) plain = 1;
    if (T < 2 || T >= MAXT) {
        fprintf(stderr, "t out of range (2..%d)\n", MAXT - 1);
        return 1;
    }
    N = 1ULL << (T - 1);
    MASK = (1ULL << (T + 1)) - 1;

    precompute();
    visited = calloc((size_t)((N + 63) / 64), sizeof(uint64_t));
    queue = malloc((size_t)N * sizeof(uint32_t));
    if (!visited || !queue) { fprintf(stderr, "out of memory\n"); return 2; }
    if (!plain) { printf("p=2 t=%d order=%llu\n", T, (unsigned long long)N); fflush(stdout); }

    t0 = time(NULL);
    orbits = 0;
    for (uint64_t root = 0; root < N; root++) {
        uint64_t head, tail;
        {
            uint64_t bit = 1ULL << (root & 63);
            uint64_t old = __atomic_fetch_or(&visited[root >> 6], bit, __ATOMIC_RELAXED);
            if (old & bit) continue;
        }
        orbits++;
        head = 0; tail = 1; queue[0] = (uint32_t)root;
        while (head < tail) {
            uint64_t start = head, end = tail;
            head = end;
            #pragma omp parallel for schedule(dynamic, 256)
            for (uint64_t qi = start; qi < end; qi++) {
                uint64_t idx = queue[qi];
                uint64_t f = (idx << 2) | 2ULL;
                for (int i = 2; i <= T; i++) {
                    uint64_t h = conj2(f, i);
                    uint64_t e = (h >> 2) & (N - 1);
                    {
                        uint64_t bit = 1ULL << (e & 63);
                        uint64_t old = __atomic_fetch_or(&visited[e >> 6], bit, __ATOMIC_RELAXED);
                        if (!(old & bit)) {
                            uint64_t pos = __sync_fetch_and_add(&tail, 1);
                            queue[pos] = (uint32_t)e;
                        }
                    }
                }
            }
        }
    }
    if (plain) {
        printf("%llu\n", (unsigned long long)orbits);
    } else {
        printf("classes=%llu time_s=%ld threads=%d\n", (unsigned long long)orbits,
               (long)(time(NULL) - t0), omp_get_max_threads());
    }
    free(visited); free(queue);
    return 0;
}
