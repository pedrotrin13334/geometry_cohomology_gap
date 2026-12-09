/****************************************************************************
**
**  gibbs_barcode.c
**
**  Dense Gibbs state and lower-star barcode of a Fisher-weighted colored
**  Schreier graph.
**
**  The GAP level wrapper GibbsBarcodeC passes the action of the generators
**  on the vertex set as flat permutation tables.  If
**
**    L = I - 1/2 sum_k theta_k (A_k + A_k^T),
**
**  then exp(-L) is computed by scaling and squaring.  The Taylor Horner
**  steps are applied with the sparse structure of L, which costs
**  O(g n^2) per step instead of O(n^3).  Only the scaling squarings are
**  dense products.
**
**  The entry point is _GibbsBarcodeC with one argument, a plain list:
**
**    1  n       number of vertices
**    2  perms   flat g*n list, perms[k*n+i] is the 1-based image of i
**    3  theta   list of g macfloats
**    4  terms   number of Taylor terms
**
**  The return value is a record with births, totalPersistence, entropy,
**  vertexCount, and coloredEdgeCount.
**
**  This file is part of geometry_cohomology_gap.
*/

#include "gap_all.h"

#include <math.h>
#include <stdlib.h>
#include <string.h>

static Int ReadIntArg(Obj list, Int pos, Int lo, Int hi, const Char * what)
{
    Obj elt = ELM_LIST(list, pos);
    Int val;

    if (!IS_INTOBJ(elt)) {
        ErrorMayQuit("GibbsBarcodeC: %s must contain small integers",
                     (Int)what, 0);
    }
    val = INT_INTOBJ(elt);
    if (val < lo || val > hi) {
        ErrorMayQuit("GibbsBarcodeC: entry of %s out of range",
                     (Int)what, 0);
    }
    return val;
}

static void MatMul(const double * A, const double * B, double * C, Int n)
{
    Int i, j, k;

    memset(C, 0, (size_t)n * (size_t)n * sizeof(double));
    for (i = 0; i < n; i++) {
        const double * Ai = A + (size_t)i * n;
        double *       Ci = C + (size_t)i * n;
        for (k = 0; k < n; k++) {
            double a = Ai[k];
            const double * Bk;
            if (a == 0.0) {
                continue;
            }
            Bk = B + (size_t)k * n;
            for (j = 0; j < n; j++) {
                Ci[j] += a * Bk[j];
            }
        }
    }
}

typedef struct {
    double w;
    Int    u;
    Int    v;
    Int    k;
} Edge;

static int EdgeColorCmp(const void * x, const void * y)
{
    const Edge * a = (const Edge *)x;
    const Edge * b = (const Edge *)y;
    if (a->u != b->u) {
        return a->u < b->u ? -1 : 1;
    }
    if (a->v != b->v) {
        return a->v < b->v ? -1 : 1;
    }
    if (a->k != b->k) {
        return a->k < b->k ? -1 : 1;
    }
    return 0;
}

static int EdgeWeightCmp(const void * x, const void * y)
{
    const Edge * a = (const Edge *)x;
    const Edge * b = (const Edge *)y;
    if (a->w < b->w) {
        return -1;
    }
    if (a->w > b->w) {
        return 1;
    }
    return 0;
}

static Int FindRoot(Int * parent, Int x)
{
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static Obj Func_GibbsBarcodeC(Obj self, Obj args)
{
    Int  n, g, terms, k, i, j, t, s, nb, m;
    Obj  permsO, thetaO, res, birthsObj;
    Int *perm, *invperm;
    double * M, * P, * Q, * tmp;
    double * theta, * p, * births;
    double norm, tr, totPers, entropy;
    Edge * edges;
    Int * parent, * rank;
    double scale;

    if (!IS_LIST(args) || LEN_LIST(args) != 4) {
        ErrorMayQuit("GibbsBarcodeC: expected a list of length 4", 0, 0);
    }

    n     = ReadIntArg(args, 1, 1, 1024, "n");
    terms = ReadIntArg(args, 4, 1, 100, "terms");

    permsO = ELM_LIST(args, 2);
    thetaO = ELM_LIST(args, 3);
    if (!IS_LIST(permsO) || !IS_LIST(thetaO)) {
        ErrorMayQuit("GibbsBarcodeC: perms and theta must be lists", 0, 0);
    }
    g = LEN_LIST(thetaO);
    if ((Int)LEN_LIST(permsO) != g * n) {
        ErrorMayQuit("GibbsBarcodeC: perms must have length g*n", 0, 0);
    }

    perm    = malloc((size_t)g * n * sizeof(Int));
    invperm = malloc((size_t)g * n * sizeof(Int));
    theta   = malloc((size_t)g * sizeof(double));
    p       = malloc((size_t)n * sizeof(double));
    M       = malloc((size_t)n * (size_t)n * sizeof(double));
    P       = malloc((size_t)n * (size_t)n * sizeof(double));
    Q       = malloc((size_t)n * (size_t)n * sizeof(double));
    parent  = malloc((size_t)n * sizeof(Int));
    rank    = calloc((size_t)n, sizeof(Int));
    edges   = malloc((size_t)(g * n > 0 ? g * n : 1) * sizeof(Edge));
    births  = malloc((size_t)(g * n > 0 ? g * n : 1) * sizeof(double));
    if (perm == 0 || invperm == 0 || theta == 0 || p == 0 || M == 0 ||
        P == 0 || Q == 0 || parent == 0 || rank == 0 || edges == 0 ||
        births == 0) {
        ErrorMayQuit("GibbsBarcodeC: out of memory", 0, 0);
    }

    for (k = 0; k < g; k++) {
        Obj th = ELM_LIST(thetaO, k + 1);
        if (!IS_MACFLOAT(th)) {
            ErrorMayQuit("GibbsBarcodeC: theta entries must be floats",
                         0, 0);
        }
        theta[k] = VAL_MACFLOAT(th);
        if (!(theta[k] > 0.0)) {
            ErrorMayQuit("GibbsBarcodeC: theta entries must be positive",
                         0, 0);
        }
    }

    for (i = 0; i < g * n; i++) {
        perm[i] = ReadIntArg(permsO, i + 1, 1, n, "perms") - 1;
    }
    for (k = 0; k < g; k++) {
        for (i = 0; i < n; i++) {
            invperm[k * n + perm[k * n + i]] = i;
        }
    }

    for (i = 0; i < n * n; i++) {
        M[i] = 0.0;
    }
    for (i = 0; i < n; i++) {
        M[i * n + i] = 1.0;
    }
    for (k = 0; k < g; k++) {
        for (i = 0; i < n; i++) {
            j = perm[k * n + i];
            M[j * n + i] -= 0.5 * theta[k];
            M[i * n + j] -= 0.5 * theta[k];
        }
    }

    for (i = 0; i < n * n; i++) {
        M[i] = -M[i];
    }

    norm = 0.0;
    for (i = 0; i < n; i++) {
        double row = 0.0;
        for (j = 0; j < n; j++) {
            row += M[i * n + j] * M[i * n + j];
        }
        if (row > norm) {
            norm = row;
        }
    }
    s = 0;
    if (norm > 1.0) {
        s = (Int)ceil(0.5 * log(norm) / log(2.0));
    }
    scale = pow(2.0, (double)s);

    for (i = 0; i < n * n; i++) {
        P[i] = 0.0;
    }
    for (i = 0; i < n; i++) {
        P[i * n + i] = 1.0;
    }
    for (t = terms; t >= 1; t--) {
        for (i = 0; i < n; i++) {
            for (j = 0; j < n; j++) {
                double val = -P[i * n + j];
                for (k = 0; k < g; k++) {
                    val += 0.5 * theta[k] *
                           (P[invperm[k * n + i] * n + j] +
                            P[perm[k * n + i] * n + j]);
                }
                Q[i * n + j] = val / (scale * (double)t);
            }
        }
        for (i = 0; i < n; i++) {
            Q[i * n + i] += 1.0;
        }
        tmp = P;
        P = Q;
        Q = tmp;
    }
    for (t = 0; t < s; t++) {
        MatMul(P, P, Q, n);
        tmp = P;
        P = Q;
        Q = tmp;
    }

    tr = 0.0;
    for (i = 0; i < n; i++) {
        tr += P[i * n + i];
    }
    for (i = 0; i < n; i++) {
        p[i] = P[i * n + i] / tr;
    }

    nb = 0;
    for (k = 0; k < g; k++) {
        for (i = 0; i < n; i++) {
            j = perm[k * n + i];
            if (i == j) {
                continue;
            }
            edges[nb].u = i < j ? i : j;
            edges[nb].v = i < j ? j : i;
            edges[nb].k = k;
            edges[nb].w = 0.0;
            nb++;
        }
    }
    qsort(edges, (size_t)nb, sizeof(Edge), EdgeColorCmp);
    m = 0;
    for (i = 0; i < nb; i++) {
        if (m == 0 || EdgeColorCmp(&edges[m - 1], &edges[i]) != 0) {
            edges[m++] = edges[i];
        }
    }
    nb = m;
    for (i = 0; i < nb; i++) {
        double pu = p[edges[i].u];
        double pv = p[edges[i].v];
        edges[i].w = pu > pv ? pu : pv;
    }
    qsort(edges, (size_t)nb, sizeof(Edge), EdgeWeightCmp);

    for (i = 0; i < n; i++) {
        parent[i] = i;
    }
    m = 0;
    for (i = 0; i < nb; i++) {
        Int ru = FindRoot(parent, edges[i].u);
        Int rv = FindRoot(parent, edges[i].v);
        if (ru != rv) {
            if (rank[ru] < rank[rv]) {
                parent[ru] = rv;
            }
            else if (rank[ru] > rank[rv]) {
                parent[rv] = ru;
            }
            else {
                parent[rv] = ru;
                rank[ru]++;
            }
        }
        else {
            births[m++] = edges[i].w;
        }
    }

    totPers = 0.0;
    for (i = 0; i < m; i++) {
        totPers += 1.0 - births[i];
    }
    entropy = 0.0;
    if (totPers > 0.0) {
        for (i = 0; i < m; i++) {
            double q = (1.0 - births[i]) / totPers;
            if (q > 0.0) {
                entropy -= q * log(q) / log(2.0);
            }
        }
    }

    res = NEW_PREC(0);
    birthsObj = NEW_PLIST(T_PLIST_CYC, m);
    SET_LEN_PLIST(birthsObj, m);
    for (i = 0; i < m; i++) {
        SET_ELM_PLIST(birthsObj, i + 1, NEW_MACFLOAT(births[i]));
    }
    AssPRec(res, RNamName("births"), birthsObj);
    AssPRec(res, RNamName("totalPersistence"), NEW_MACFLOAT(totPers));
    AssPRec(res, RNamName("entropy"), NEW_MACFLOAT(entropy));
    AssPRec(res, RNamName("vertexCount"), INTOBJ_INT(n));
    AssPRec(res, RNamName("coloredEdgeCount"), INTOBJ_INT(nb));

    free(perm);
    free(invperm);
    free(theta);
    free(p);
    free(M);
    free(P);
    free(Q);
    free(parent);
    free(rank);
    free(edges);
    free(births);

    return res;
}

static StructGVarFunc GVarFuncs[] = {
    GVAR_FUNC(_GibbsBarcodeC, 1, "args"),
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
    .name = "gibbs_barcode",
    .initKernel = InitKernel,
    .initLibrary = InitLibrary,
};

StructInitInfo * Init__Dynamic(void)
{
    return &module;
}
