/* Nottingham group over F_q, q = p^d.
 *
 * N_q(t) = { x -> x + a_2 x^2 + ... + a_t x^t },  a_i in F_q.
 * Order q^(t-1).  Elements are encoded as base-q coefficient vectors.
 * Conjugation by e_i(x) = x + x^i uses truncated power series with
 * field arithmetic.  Orbits are counted by breadth-first search.
 *
 * Standalone: nottingham_fq p d t
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_T 120
#define MAX_Q 128

static int P, D, Q, T;
static int ADD[MAX_Q][MAX_Q];
static int MUL[MAX_Q][MAX_Q];
static int INV[MAX_Q];
static int INVGEN[MAX_T + 1][MAX_T + 1];

/* element encoding: base-p digits, little endian */
static int elem_digit(int a, int i) { return (a / (int)(1)) % P; }

static int powp(int e)
{
    int r = 1;
    while (e-- > 0) r *= P;
    return r;
}

static int get_digit(int a, int i)
{
    int base = powp(i);
    return (a / base) % P;
}

static void build_field(int *poly)
{
    int a, b, i, j, k;
    int c[2 * MAX_Q];
    int base;
    for (a = 0; a < Q; a++) for (b = 0; b < Q; b++) {
        int s = 0;
        base = 1;
        for (i = 0; i < D; i++) {
            int da = get_digit(a, i), db = get_digit(b, i);
            s += ((da + db) % P) * base;
            base *= P;
        }
        ADD[a][b] = s;
    }
    for (a = 0; a < Q; a++) for (b = 0; b < Q; b++) {
        for (k = 0; k < 2 * D; k++) c[k] = 0;
        for (i = 0; i < D; i++) {
            int da = get_digit(a, i);
            for (j = 0; j < D; j++) {
                int db = get_digit(b, j);
                c[i + j] = (c[i + j] + da * db) % P;
            }
        }
        for (k = 2 * D - 2; k >= D; k--) {
            int coef = c[k];
            if (coef == 0) continue;
            for (i = 0; i < D; i++) {
                c[k - D + i] = (c[k - D + i] - coef * poly[i]) % P;
                if (c[k - D + i] < 0) c[k - D + i] += P;
            }
        }
        {
            int s = 0;
            base = 1;
            for (i = 0; i < D; i++) {
                s += c[i] * base;
                base *= P;
            }
            MUL[a][b] = s;
        }
    }
    for (a = 1; a < Q; a++) {
        INV[a] = -1;
        for (b = 1; b < Q; b++) if (MUL[a][b] == 1) { INV[a] = b; break; }
    }
}

static void mul_trunc(const int *A, const int *B, int *C)
{
    int i, j;
    for (i = 0; i <= T; i++) C[i] = 0;
    for (i = 0; i <= T; i++) {
        if (A[i] == 0) continue;
        for (j = 0; i + j <= T; j++) {
            if (B[j] == 0) continue;
            C[i + j] = ADD[C[i + j]][MUL[A[i]][B[j]]];
        }
    }
}

static void compose(const int *A, const int *B, int *C)
{
    int Pw[MAX_T + 1], tmp[MAX_T + 1];
    int i, k;
    for (k = 0; k <= T; k++) { C[k] = B[k]; Pw[k] = B[k]; }
    for (i = 2; i <= T; i++) {
        mul_trunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) Pw[k] = tmp[k];
        if (A[i] != 0) {
            for (k = 0; k <= T; k++)
                C[k] = ADD[C[k]][MUL[A[i]][Pw[k]]];
        }
    }
}

static void precompute_inverses(void)
{
    int i, k, n, d, j;
    for (i = 2; i <= T; i++) {
        for (k = 0; k <= T; k++) INVGEN[i][k] = 0;
        INVGEN[i][1] = 1 % P;
        for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
            long long b = 1, coeff;
            for (j = 1; j <= n; j++) b = b * (n * i - j + 1) / j;
            coeff = b / d;
            if (n % 2 == 1) coeff = -coeff;
            INVGEN[i][d] = (int)(((coeff % P) + P) % P);
        }
    }
}

static void conjugate(const int *f, int i, int *h)
{
    int y[MAX_T + 1], pw[MAX_T + 1], tmp[MAX_T + 1];
    int k, j;
    compose(f, INVGEN[i], y);
    for (k = 0; k <= T; k++) { h[k] = y[k]; pw[k] = y[k]; }
    for (j = 2; j <= i; j++) {
        mul_trunc(pw, y, tmp);
        for (k = 0; k <= T; k++) pw[k] = tmp[k];
    }
    for (k = 0; k <= T; k++) h[k] = ADD[h[k]][pw[k]];
}

int main(int argc, char **argv)
{
    int a, b, i, j, k;
    long long N, orbits;
    unsigned char *visited;
    int *queue;
    int f[MAX_T + 1], h[MAX_T + 1];
    int poly[MAX_Q + 1];

    if (argc != 4) { fprintf(stderr, "usage: %s p d t\n", argv[0]); return 1; }
    P = atoi(argv[1]); D = atoi(argv[2]); T = atoi(argv[3]);
    Q = 1;
    for (i = 0; i < D; i++) Q *= P;
    if (Q > MAX_Q || T > MAX_T) { fprintf(stderr, "too large\n"); return 1; }

    /* irreducible polynomials: q=9 x^2+1, q=27 x^3+2x+1, q=25 x^2+2,
       q=49 x^2+1, q=4 x^2+x+1 */
    for (i = 0; i <= Q; i++) poly[i] = 0;
    if (D == 1) { /* prime field, no reduction polynomial */ }
    else if (P == 3 && D == 2) { poly[0] = 1; poly[2] = 1; }
    else if (P == 3 && D == 3) { poly[0] = 1; poly[1] = 2; poly[3] = 1; }
    else if (P == 5 && D == 2) { poly[0] = 2; poly[2] = 1; }
    else if (P == 7 && D == 2) { poly[0] = 1; poly[2] = 1; }
    else if (P == 2 && D == 2) { poly[0] = 1; poly[1] = 1; poly[2] = 1; }
    else { fprintf(stderr, "no polynomial table for p=%d d=%d\n", P, D); return 1; }

    build_field(poly);
    precompute_inverses();

    N = 1;
    for (i = 0; i < T - 1; i++) N *= Q;
    printf("p=%d d=%d q=%d t=%d order=%lld\n", P, D, Q, T, N);
    fflush(stdout);
    if (N > 400000000LL) { fprintf(stderr, "order too large\n"); return 2; }

    visited = calloc((size_t)N, 1);
    queue = malloc((size_t)N * sizeof(int));
    if (!visited || !queue) { fprintf(stderr, "out of memory\n"); return 3; }

    orbits = 0;
    for (long long root = 0; root < N; root++) {
        long long head, tail;
        if (visited[root]) continue;
        orbits++;
        head = 0; tail = 1; queue[0] = (int)root;
        visited[root] = 1;
        while (head < tail) {
            int cur = queue[head++];
            long long tmp = cur;
            for (k = 0; k <= T; k++) f[k] = 0;
            for (k = 2; k <= T; k++) { f[k] = (int)(tmp % Q); tmp /= Q; }
            for (i = 2; i <= T; i++) {
                long long e = 0;
                int hh;
                conjugate(f, i, h);
                for (hh = T; hh >= 2; hh--) e = e * Q + h[hh];
                if (!visited[e]) { visited[e] = 1; queue[tail++] = (int)e; }
            }
        }
    }
    printf("classes=%lld\n", orbits);
    free(visited); free(queue);
    return 0;
}
