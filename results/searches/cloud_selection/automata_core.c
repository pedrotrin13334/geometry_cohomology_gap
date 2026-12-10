/* automata_core.c
 *
 * Exact level groups of finite Mealy automata, with early abortion.
 *
 * For each automaton and level n the core computes the permutations of
 * the states on the q^n words, enumerates the generated group with a
 * hash set of permutations, and counts its conjugacy classes by the
 * orbit method.  The class count is aborted as soon as it exceeds the
 * requested maximum, and the enumeration is aborted when the group
 * order exceeds the requested maximum.  Aborted cases are reported to
 * the Python caller, which can fall back to GAP.
 *
 * Permutations of degree at most 65535 are stored as uint16 images.
 *
 * Build:
 *   gcc -O3 -march=native -fopenmp -fPIC -shared automata_core.c \
 *       -o automata_core.so -lm
 */

#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifdef _OPENMP
#include <omp.h>
#endif

/* ------------------------------------------------------------------ */
/* Element set with a hash table                                      */
/* ------------------------------------------------------------------ */

typedef struct {
    uint16_t *data;   /* m * deg images, contiguous */
    int64_t m;        /* number of elements stored */
    int64_t alloc;    /* current capacity in elements */
    int64_t cap;      /* maximum number of elements */
    int deg;
    int64_t *table;   /* open addressing, stores index + 1 */
    uint64_t mask;
} ESet;

static uint64_t hash_perm(const uint16_t *p, int64_t deg)
{
    uint64_t h = 1469598103934665603ULL;
    int64_t i;
    for (i = 0; i < deg; i++) {
        h ^= (uint64_t)p[i];
        h *= 1099511628211ULL;
    }
    return h;
}

static int eset_table_alloc(ESet *s, uint64_t size)
{
    s->table = (int64_t *)calloc((size_t)size, sizeof(int64_t));
    if (!s->table)
        return -1;
    s->mask = size - 1;
    return 0;
}

static int eset_rehash(ESet *s, uint64_t newsize)
{
    int64_t *old = s->table;
    uint64_t oldmask = s->mask;
    int64_t *nt = (int64_t *)calloc((size_t)newsize, sizeof(int64_t));
    uint64_t i;
    if (!nt)
        return -1;
    for (i = 0; i <= oldmask; i++) {
        int64_t v = old[i];
        if (!v)
            continue;
        {
            int64_t idx = v - 1;
            uint64_t pos = hash_perm(s->data + idx * (int64_t)s->deg,
                                     s->deg) & (newsize - 1);
            while (nt[pos])
                pos = (pos + 1) & (newsize - 1);
            nt[pos] = v;
        }
    }
    free(old);
    s->table = nt;
    s->mask = newsize - 1;
    return 0;
}

static int eset_init(ESet *s, int deg, int64_t cap, int64_t initial)
{
    uint64_t tsize;
    memset(s, 0, sizeof(*s));
    s->deg = deg;
    s->cap = cap;
    s->alloc = initial < 16 ? 16 : initial;
    if (s->alloc > cap)
        s->alloc = cap;
    s->data = (uint16_t *)malloc((size_t)(s->alloc * (int64_t)deg) *
                                 sizeof(uint16_t));
    if (!s->data)
        return -1;
    tsize = 128;
    while (tsize < (uint64_t)(2 * s->alloc))
        tsize <<= 1;
    if (eset_table_alloc(s, tsize) != 0) {
        free(s->data);
        s->data = NULL;
        return -1;
    }
    return 0;
}

static void eset_free(ESet *s)
{
    free(s->data);
    free(s->table);
    s->data = NULL;
    s->table = NULL;
}

static int eset_grow(ESet *s)
{
    int64_t newalloc = s->alloc * 2;
    uint16_t *nd;
    if (newalloc > s->cap)
        newalloc = s->cap;
    if (newalloc <= s->alloc)
        return -1;
    nd = (uint16_t *)realloc(s->data,
                             (size_t)(newalloc * (int64_t)s->deg) *
                             sizeof(uint16_t));
    if (!nd)
        return -1;
    s->data = nd;
    s->alloc = newalloc;
    if ((uint64_t)(2 * s->alloc) > s->mask + 1) {
        uint64_t newsize = (s->mask + 1) << 1;
        while (newsize < (uint64_t)(2 * s->alloc))
            newsize <<= 1;
        if (eset_rehash(s, newsize) != 0)
            return -1;
    }
    return 0;
}

/* Returns the index of p, or -1 if absent (insert == 0), or -2 if the
 * cap is reached (insert == 1).  Inserts p when insert == 1. */
static int64_t eset_find(ESet *s, const uint16_t *p, int insert)
{
    uint64_t pos = hash_perm(p, s->deg) & s->mask;
    int64_t idx;
    while (s->table[pos]) {
        idx = s->table[pos] - 1;
        if (memcmp(s->data + idx * (int64_t)s->deg, p,
                   (size_t)s->deg * sizeof(uint16_t)) == 0)
            return idx;
        pos = (pos + 1) & s->mask;
    }
    if (!insert)
        return -1;
    if (s->m >= s->cap)
        return -2;
    if (s->m >= s->alloc) {
        if (eset_grow(s) != 0)
            return -2;
        pos = hash_perm(p, s->deg) & s->mask;
        while (s->table[pos]) {
            idx = s->table[pos] - 1;
            if (memcmp(s->data + idx * (int64_t)s->deg, p,
                       (size_t)s->deg * sizeof(uint16_t)) == 0)
                return idx;
            pos = (pos + 1) & s->mask;
        }
    }
    memcpy(s->data + s->m * (int64_t)s->deg, p,
           (size_t)s->deg * sizeof(uint16_t));
    s->table[pos] = s->m + 1;
    return s->m++;
}

/* ------------------------------------------------------------------ */
/* Level permutations                                                 */
/* ------------------------------------------------------------------ */

/* Write the n-level permutations of the states into perms, which must
 * hold d * q^n uint16 values.  Returns 0 on success, -1 on degree
 * overflow or allocation failure. */
static int level_perms(int q, int d, const int *trans, const int *out,
                       int n, uint16_t *perms)
{
    int64_t size = 1;
    int64_t deg = 1;
    int step, s, x;
    int64_t u;
    uint16_t *buf, *nxt;

    for (step = 0; step < n; step++) {
        if (deg > 65535 / q)
            return -1;
        deg *= q;
    }
    buf = (uint16_t *)malloc((size_t)((int64_t)d * deg) *
                             sizeof(uint16_t));
    nxt = (uint16_t *)malloc((size_t)((int64_t)d * deg) *
                             sizeof(uint16_t));
    if (!buf || !nxt) {
        free(buf);
        free(nxt);
        return -1;
    }
    for (s = 0; s < d; s++)
        buf[s] = 0;
    for (step = 0; step < n; step++) {
        int64_t newsize = size * q;
        for (s = 0; s < d; s++) {
            const int *outs = out + (int64_t)s * q;
            const int *trs = trans + (int64_t)s * q;
            uint16_t *dst = nxt + (int64_t)s * newsize;
            const uint16_t *src = buf + (int64_t)s * size;
            for (x = 0; x < q; x++) {
                int y = outs[x];
                int t = trs[x];
                const uint16_t *sec = buf + (int64_t)t * size;
                uint16_t *blk = dst + (int64_t)x * size;
                for (u = 0; u < size; u++)
                    blk[u] = (uint16_t)((int64_t)y * size + sec[u]);
            }
        }
        {
            uint16_t *tmp = buf;
            buf = nxt;
            nxt = tmp;
        }
        size = newsize;
    }
    memcpy(perms, buf, (size_t)((int64_t)d * deg) * sizeof(uint16_t));
    free(buf);
    free(nxt);
    return 0;
}

int level_perms_export(int q, int d, const int *trans, const int *out,
                       int n, unsigned short *out_perms)
{
    return level_perms(q, d, trans, out, n, (uint16_t *)out_perms);
}

/* Export only the first ngens level-n permutations, which is enough for
 * a GAP computation of a group with a small generating set. */
int level_perms_export_subset(int q, int d, const int *trans,
                              const int *out, int n, int ngens,
                              unsigned short *out_perms)
{
    int64_t deg = 1;
    int step;
    uint16_t *full;
    for (step = 0; step < n; step++) {
        if (deg > 65535 / q)
            return -1;
        deg *= q;
    }
    if (ngens < 1)
        ngens = 1;
    if (ngens > d)
        ngens = d;
    full = (uint16_t *)malloc((size_t)((int64_t)d * deg) *
                              sizeof(uint16_t));
    if (!full)
        return -1;
    if (level_perms(q, d, trans, out, n, full) != 0) {
        free(full);
        return -1;
    }
    memcpy(out_perms, full, (size_t)((int64_t)ngens * deg) *
           sizeof(uint16_t));
    free(full);
    return 0;
}

/* ------------------------------------------------------------------ */
/* Closure and conjugacy classes                                      */
/* ------------------------------------------------------------------ */

/* Close the set under right multiplication by the generators.
 * gens holds ngens permutations of degree s->deg.  Returns 0 on
 * success and -1 when the order cap is reached. */
static int group_closure(ESet *s, const uint16_t *gens, int ngens)
{
    int deg = s->deg;
    uint16_t *tmp = (uint16_t *)malloc((size_t)deg * sizeof(uint16_t));
    uint16_t *cur = (uint16_t *)malloc((size_t)deg * sizeof(uint16_t));
    int64_t i;
    int g, j;
    if (!tmp || !cur) {
        free(tmp);
        free(cur);
        return -2;
    }
    for (i = 0; i < s->m; i++) {
        /* Copy the element because eset_find can realloc s->data. */
        memcpy(cur, s->data + i * (int64_t)deg,
               (size_t)deg * sizeof(uint16_t));
        for (g = 0; g < ngens; g++) {
            const uint16_t *gv = gens + (int64_t)g * deg;
            int64_t r;
            for (j = 0; j < deg; j++)
                tmp[j] = cur[gv[j]];
            r = eset_find(s, tmp, 1);
            if (r == -2) {
                free(tmp);
                free(cur);
                return -1;
            }
            if (r == -1) {
                free(tmp);
                free(cur);
                return -2;
            }
        }
    }
    free(tmp);
    free(cur);
    return 0;
}

/* Count conjugacy classes by the orbit method.  gens and invs hold
 * ngens permutations and their inverses.  Returns 0 on success, -2 if
 * the class count exceeds max_classes, -3 on allocation failure. */
static int class_count(ESet *s, const uint16_t *gens,
                       const uint16_t *invs, int ngens,
                       int64_t max_classes, int64_t *classes_out,
                       int64_t *central_out, int64_t *maxsize_out)
{
    int64_t n = s->m;
    int deg = s->deg;
    unsigned char *seen = (unsigned char *)calloc((size_t)n, 1);
    int64_t *queue = (int64_t *)malloc((size_t)n * sizeof(int64_t));
    uint16_t *t1 = (uint16_t *)malloc((size_t)deg * sizeof(uint16_t));
    uint16_t *t2 = (uint16_t *)malloc((size_t)deg * sizeof(uint16_t));
    int64_t classes = 0;
    int64_t central = 0;
    int64_t maxsize = 0;
    int64_t i;
    int k, j;
    *central_out = 0;
    *maxsize_out = 0;
    if (!seen || !queue || !t1 || !t2) {
        free(seen);
        free(queue);
        free(t1);
        free(t2);
        return -3;
    }
    for (i = 0; i < n; i++) {
        int64_t head, tail;
        if (seen[i])
            continue;
        classes++;
        if (classes > max_classes) {
            *central_out = central;
            *maxsize_out = maxsize;
            free(seen);
            free(queue);
            free(t1);
            free(t2);
            return -2;
        }
        head = 0;
        tail = 0;
        queue[tail++] = i;
        seen[i] = 1;
        while (head < tail) {
            int64_t idx = queue[head++];
            const uint16_t *x = s->data + idx * (int64_t)deg;
            for (k = 0; k < ngens; k++) {
                const uint16_t *gv = gens + (int64_t)k * deg;
                const uint16_t *gi = invs + (int64_t)k * deg;
                int64_t r;
                for (j = 0; j < deg; j++)
                    t1[j] = x[gi[j]];
                for (j = 0; j < deg; j++)
                    t2[j] = gv[t1[j]];
                r = eset_find(s, t2, 0);
                if (r >= 0 && !seen[r]) {
                    seen[r] = 1;
                    queue[tail++] = r;
                }
            }
        }
        if (tail == 1)
            central++;
        if (tail > maxsize)
            maxsize = tail;
    }
    *classes_out = classes;
    *central_out = central;
    *maxsize_out = maxsize;
    free(seen);
    free(queue);
    free(t1);
    free(t2);
    return 0;
}

/* ------------------------------------------------------------------ */
/* Batch evaluation                                                   */
/* ------------------------------------------------------------------ */

/* Status codes:
 *   0  order and classes computed
 *  -1  group order exceeded max_order (fallback recommended)
 *  -2  class count exceeded max_classes (atom can be dropped)
 *  -3  allocation failure (fallback recommended)
 *  -4  degree exceeded 65535 (fallback recommended)
 */
int evaluate_level_batch(int q, int d, int ngens,
                         const int *trans, const int *out,
                         int n, int count,
                         long long max_order, long long max_classes,
                         int threads,
                         long long *orders, long long *classes,
                         long long *central, long long *maxclass,
                         int *status)
{
    int64_t deg = 1;
    int step, a;
    if (ngens < 1 || ngens > d)
        ngens = d;
    for (step = 0; step < n; step++) {
        if (deg > 65535 / q) {
            for (a = 0; a < count; a++) {
                orders[a] = 0;
                classes[a] = 0;
                status[a] = -4;
            }
            return 0;
        }
        deg *= q;
    }
#ifdef _OPENMP
    {
        int nt = threads > 0 ? threads : omp_get_max_threads();
#pragma omp parallel for schedule(dynamic) num_threads(nt)
#endif
        for (a = 0; a < count; a++) {
            const int *ta = trans + (int64_t)a * d * q;
            const int *oa = out + (int64_t)a * d * q;
            uint16_t *genbuf = (uint16_t *)malloc(
                (size_t)((int64_t)d * deg) * sizeof(uint16_t));
            uint16_t *gens = (uint16_t *)malloc(
                (size_t)((int64_t)ngens * deg) * sizeof(uint16_t));
            uint16_t *invs = (uint16_t *)malloc(
                (size_t)((int64_t)ngens * deg) * sizeof(uint16_t));
            ESet s;
            int s0;
            int64_t j;
            orders[a] = 0;
            classes[a] = 0;
            if (central)
                central[a] = 0;
            if (maxclass)
                maxclass[a] = 0;
            status[a] = -3;
            if (!genbuf || !gens || !invs)
                goto done;
            if (level_perms(q, d, ta, oa, n, genbuf) != 0)
                goto done;
            /* A finite semigroup of permutations is a group, so the
             * closure needs the generators only.  Their inverses are
             * still needed to evaluate the conjugating maps.  Only the
             * first ngens states generate the group; the remaining
             * states are sections. */
            for (s0 = 0; s0 < ngens; s0++) {
                const uint16_t *p = genbuf + (int64_t)s0 * deg;
                uint16_t *dst = gens + (int64_t)s0 * deg;
                uint16_t *inv = invs + (int64_t)s0 * deg;
                memcpy(dst, p, (size_t)deg * sizeof(uint16_t));
                for (j = 0; j < deg; j++)
                    inv[p[j]] = (uint16_t)j;
            }
            if (max_order < 1)
                max_order = 1;
            if (eset_init(&s, (int)deg, (int64_t)max_order, 64) != 0)
                goto done;
            {
                uint16_t *ident = (uint16_t *)malloc(
                    (size_t)deg * sizeof(uint16_t));
                if (!ident) {
                    eset_free(&s);
                    goto done;
                }
                for (j = 0; j < deg; j++)
                    ident[j] = (uint16_t)j;
                if (eset_find(&s, ident, 1) != 0) {
                    free(ident);
                    eset_free(&s);
                    goto done;
                }
                free(ident);
            }
            {
                int rc = group_closure(&s, gens, ngens);
                if (rc == -1) {
                    orders[a] = max_order + 1;
                    status[a] = -1;
                    eset_free(&s);
                    goto done;
                }
                if (rc != 0) {
                    eset_free(&s);
                    goto done;
                }
            }
            {
                int64_t ncls = 0, ncentral = 0, nmaxcls = 0;
                int rc = class_count(&s, gens, invs, ngens,
                                     (int64_t)max_classes, &ncls,
                                     &ncentral, &nmaxcls);
                orders[a] = (long long)s.m;
                if (central)
                    central[a] = (long long)ncentral;
                if (maxclass)
                    maxclass[a] = (long long)nmaxcls;
                if (rc == 0) {
                    classes[a] = (long long)ncls;
                    status[a] = 0;
                } else if (rc == -2) {
                    classes[a] = max_classes + 1;
                    status[a] = -2;
                }
            }
            eset_free(&s);
        done:
            free(genbuf);
            free(gens);
            free(invs);
        }
#ifdef _OPENMP
    }
#endif
    return 0;
}
