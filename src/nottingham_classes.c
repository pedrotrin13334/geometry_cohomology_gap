/****************************************************************************
**
**  nottingham_classes.c
**
**  Number of conjugacy classes of the finite Nottingham quotients
**
**    N_p(t) = { x -> x + a_2 x^2 + ... + a_t x^t }
**
**  of order p^(t-1).  Elements are encoded as base-p coefficient vectors.
**  Conjugation by the elementary generators e_i(x) = x + x^i is computed
**  with truncated power series.  The compositional inverse of e_i has
**  coefficients
**
**    (-1)^n binom(n i, n) / (n (i-1) + 1)
**
**  at degree n(i-1)+1.  Orbits of the conjugation action are counted by
**  breadth-first search.
**
**  The GAP entry point is _NottinghamClassNumberC, taking a pair [p,t].
**
**  This file is part of geometry_cohomology_gap.
*/

#include "gap_all.h"

#include <stdlib.h>
#include <string.h>

#define NC_MAX_T 100
#define NC_MAX_ELEMENTS 150000000ULL

static int P, T;

static void MulTrunc(const int * A, const int * B, int * C)
{
    int i, j;
    for (i = 0; i <= T; i++) {
        C[i] = 0;
    }
    for (i = 0; i <= T; i++) {
        if (A[i] == 0) {
            continue;
        }
        for (j = 0; i + j <= T; j++) {
            if (B[j] == 0) {
                continue;
            }
            C[i + j] = (C[i + j] + A[i] * B[j]) % P;
        }
    }
}

/* C = A o B, truncated at degree T */
static void Compose(const int * A, const int * B, int * C)
{
    int Pw[NC_MAX_T + 1], tmp[NC_MAX_T + 1];
    int i, k;

    for (k = 0; k <= T; k++) {
        C[k] = B[k];
    }
    for (k = 0; k <= T; k++) {
        Pw[k] = B[k];
    }
    for (i = 2; i <= T; i++) {
        MulTrunc(Pw, B, tmp);
        for (k = 0; k <= T; k++) {
            Pw[k] = tmp[k];
        }
        if (A[i] != 0) {
            for (k = 0; k <= T; k++) {
                C[k] = (C[k] + A[i] * Pw[k]) % P;
            }
        }
    }
}

static void InverseGenerator(int i, int * inv)
{
    int k, n, d, j;

    for (k = 0; k <= T; k++) {
        inv[k] = 0;
    }
    inv[1] = 1;
    for (n = 1; (d = 1 + n * (i - 1)) <= T; n++) {
        long long binom = 1;
        long long coeff;
        for (j = 1; j <= n; j++) {
            binom = binom * (n * i - j + 1) / j;
        }
        coeff = binom / d;
        if (n % 2 == 1) {
            coeff = -coeff;
        }
        inv[d] = (int)(((coeff % P) + P) % P);
    }
}

static void Conjugate(const int * f, int i, int * h)
{
    int inv[NC_MAX_T + 1], y[NC_MAX_T + 1];
    int pw[NC_MAX_T + 1], tmp[NC_MAX_T + 1];
    int k, j;

    InverseGenerator(i, inv);
    Compose(f, inv, y);
    for (k = 0; k <= T; k++) {
        h[k] = y[k];
        pw[k] = y[k];
    }
    for (j = 2; j <= i; j++) {
        MulTrunc(pw, y, tmp);
        for (k = 0; k <= T; k++) {
            pw[k] = tmp[k];
        }
    }
    for (k = 0; k <= T; k++) {
        h[k] = (h[k] + pw[k]) % P;
    }
}

static Obj Func_NottinghamClassNumberC(Obj self, Obj args)
{
    unsigned long long N, idx, orbits;
    unsigned int * queue;
    unsigned char * visited;
    int f[NC_MAX_T + 1], h[NC_MAX_T + 1];
    int i, k, p, t;
    Obj res;

    if (!IS_LIST(args) || LEN_LIST(args) != 2) {
        ErrorMayQuit("NottinghamClassNumberC: expected a pair [p,t]", 0, 0);
    }
    if (!IS_INTOBJ(ELM_LIST(args, 1)) || !IS_INTOBJ(ELM_LIST(args, 2))) {
        ErrorMayQuit("NottinghamClassNumberC: p and t must be small integers",
                     0, 0);
    }
    p = INT_INTOBJ(ELM_LIST(args, 1));
    t = INT_INTOBJ(ELM_LIST(args, 2));
    if (p < 2 || t < 2 || t > NC_MAX_T) {
        ErrorMayQuit("NottinghamClassNumberC: need p >= 2 and 2 <= t <= 100",
                     0, 0);
    }

    N = 1;
    for (i = 0; i < t - 1; i++) {
        N *= (unsigned long long)p;
        if (N > NC_MAX_ELEMENTS) {
            ErrorMayQuit("NottinghamClassNumberC: quotient order exceeds the limit",
                         0, 0);
        }
    }

    P = p;
    T = t;
    visited = calloc((size_t)N, 1);
    queue = malloc((size_t)N * sizeof(unsigned int));
    if (visited == 0 || queue == 0) {
        free(visited);
        free(queue);
        ErrorMayQuit("NottinghamClassNumberC: out of memory", 0, 0);
    }

    orbits = 0;
    for (idx = 0; idx < N; idx++) {
        unsigned long long head, tail;
        if (visited[idx]) {
            continue;
        }
        orbits++;
        head = 0;
        tail = 1;
        queue[0] = (unsigned int)idx;
        visited[idx] = 1;
        while (head < tail) {
            unsigned int cur = queue[head++];
            unsigned long long tmp = cur;
            for (k = 2; k <= T; k++) {
                f[k] = (int)(tmp % P);
                tmp /= P;
            }
            f[0] = 0;
            f[1] = 0;
            for (i = 2; i <= T; i++) {
                unsigned long long e = 0;
                int hh;
                Conjugate(f, i, h);
                for (hh = T; hh >= 2; hh--) {
                    e = e * P + h[hh];
                }
                if (!visited[e]) {
                    visited[e] = 1;
                    queue[tail++] = (unsigned int)e;
                }
            }
        }
    }

    free(visited);
    free(queue);

    res = NEW_PREC(0);
    AssPRec(res, RNamName("classes"), INTOBJ_INT((Int)orbits));
    AssPRec(res, RNamName("order"), INTOBJ_INT((Int)N));
    AssPRec(res, RNamName("p"), INTOBJ_INT(p));
    AssPRec(res, RNamName("t"), INTOBJ_INT(t));
    return res;
}

static StructGVarFunc GVarFuncs[] = {
    GVAR_FUNC(_NottinghamClassNumberC, 1, "args"),
    { 0 }
};

static Int InitKernel(StructInitInfo * module)
{
    InitHdlrFuncsFromTable(GVarFuncs);
    return 0;
}

static Int InitLibrary(StructInitInfo * module)
{
    InitGVarFuncsFromTable(GVarFuncs);
    return 0;
}

static StructInitInfo module = {
    .type = MODULE_DYNAMIC,
    .name = "nottingham",
    .initKernel = InitKernel,
    .initLibrary = InitLibrary,
};

StructInitInfo * Init__Dynamic(void)
{
    return &module;
}
