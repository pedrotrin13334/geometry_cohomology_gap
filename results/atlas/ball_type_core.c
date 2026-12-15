/* Ball cycle-type C core for an exported level action.
 *
 * Reads a generator file (one generator per line, comma-separated
 * 1-based images of a permutation of N points), BFS the ball with the
 * generators and inverses, and interns the sorted cycle lengths, so
 * the distinct cycle types and the maximum type fiber are counted
 * exactly.
 *
 * Usage: ball_type_core FILE RMAX
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SEEN_BITS 23
#define SEEN_SIZE (1u << SEEN_BITS)
#define SEEN_MASK (SEEN_SIZE - 1)
#define TYPE_SIZE (1u << 20)
#define TYPE_MASK (TYPE_SIZE - 1)

static uint32_t N, NG;
static uint32_t **G, **Gi;

static uint32_t *store;
static size_t store_cap, store_n;
static int32_t *seen;

typedef struct { uint64_t hash; uint32_t len; uint64_t count; uint8_t *bytes; } Type;
static Type *types;
static uint32_t ntype, captype;
static int32_t *type_slot;
static uint64_t max_fiber;
static uint8_t *tvis;
static uint32_t *tlens;

static void die(const char *s) { fprintf(stderr, "%s\n", s); exit(1); }

static uint64_t hash_bytes(const void *p, size_t len) {
    const uint8_t *b = (const uint8_t *)p;
    uint64_t h = 1469598103934665603ULL;
    for (size_t i = 0; i < len; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

static int cmp_u32(const void *a, const void *b) {
    uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b;
    return (x > y) - (x < y);
}

static int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

static int seen_insert(const uint32_t *p) {
    uint64_t h = hash_bytes(p, (size_t)N * 4);
    uint32_t s = (uint32_t)h & SEEN_MASK;
    while (seen[s] >= 0) {
        uint32_t e = (uint32_t)seen[s];
        if (memcmp(store + (size_t)e * N, p, (size_t)N * 4) == 0) return 0;
        s = (s + 1) & SEEN_MASK;
    }
    if (store_n == store_cap) {
        store_cap = store_cap ? store_cap * 2 : 4096;
        store = realloc(store, store_cap * (size_t)N * 4);
        if (!store) die("store realloc");
    }
    memcpy(store + store_n * N, p, (size_t)N * 4);
    seen[s] = (int32_t)store_n;
    store_n++;
    return 1;
}

static uint32_t type_serialize(const uint32_t *p, uint8_t *buf) {
    memset(tvis, 0, N);
    uint32_t c = 0;
    for (uint32_t i = 0; i < N; i++) {
        if (tvis[i]) continue;
        uint32_t l = 0, j = i;
        while (!tvis[j]) { tvis[j] = 1; j = p[j]; l++; }
        tlens[c++] = l;
    }
    qsort(tlens, c, sizeof(uint32_t), cmp_u32);
    uint32_t *hdr = (uint32_t *)buf;
    hdr[0] = c;
    memcpy(buf + 4, tlens, (size_t)c * 4);
    return 4 + c * 4;
}

static int intern_type(const uint8_t *buf, uint32_t len) {
    uint64_t h = hash_bytes(buf, len);
    uint32_t s = (uint32_t)h & TYPE_MASK;
    while (type_slot[s] >= 0) {
        Type *e = &types[type_slot[s]];
        if (e->len == len && e->hash == h && memcmp(e->bytes, buf, len) == 0) {
            e->count++;
            if (e->count > max_fiber) max_fiber = e->count;
            return type_slot[s];
        }
        s = (s + 1) & TYPE_MASK;
    }
    if (ntype == captype) {
        captype = captype ? captype * 2 : 1024;
        types = realloc(types, captype * sizeof(Type));
        if (!types) die("types realloc");
    }
    Type *e = &types[ntype];
    e->hash = h; e->len = len; e->count = 1;
    e->bytes = malloc(len);
    if (!e->bytes) die("type bytes");
    memcpy(e->bytes, buf, len);
    type_slot[s] = (int32_t)ntype;
    ntype++;
    if (max_fiber < 1) max_fiber = 1;
    return (int)(ntype - 1);
}

static uint32_t *parse_line(const char *s, uint32_t *n) {
    uint32_t cnt = 1;
    for (const char *p = s; *p; p++) if (*p == ',') cnt++;
    uint32_t *out = malloc((size_t)cnt * 4);
    if (!out) die("line malloc");
    uint32_t i = 0;
    const char *p = s;
    while (*p) {
        char *end;
        long v = strtol(p, &end, 10);
        if (end == p) break;
        out[i++] = (uint32_t)(v - 1);
        p = end;
        if (*p == ',') p++;
    }
    *n = i;
    return out;
}

static void load_gens(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) die("open gens failed");
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = malloc((size_t)sz + 1);
    if (!buf || fread(buf, 1, (size_t)sz, f) != (size_t)sz) die("read gens failed");
    buf[sz] = 0;
    fclose(f);
    NG = 0;
    for (long i = 0; i < sz; i++) if (buf[i] == '\n') NG++;
    if (sz > 0 && buf[sz - 1] != '\n') NG++;
    G = malloc(NG * sizeof(uint32_t *));
    Gi = malloc(NG * sizeof(uint32_t *));
    if (!G || !Gi) die("gens malloc");
    uint32_t idx = 0;
    char *line = buf;
    while (*line && idx < NG) {
        char *nl = strchr(line, '\n');
        if (nl) *nl = 0;
        if (*line) {
            uint32_t n = 0;
            G[idx] = parse_line(line, &n);
            if (idx == 0) N = n;
            else if (n != N) die("inconsistent generator length");
            idx++;
        }
        if (!nl) break;
        line = nl + 1;
    }
    NG = idx;
    for (uint32_t g = 0; g < NG; g++) {
        Gi[g] = malloc((size_t)N * 4);
        if (!Gi[g]) die("inv malloc");
        for (uint32_t i = 0; i < N; i++) Gi[g][G[g][i]] = i;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) die("usage: ball_type_core FILE RMAX");
    int RMAX = atoi(argv[2]);
    load_gens(argv[1]);
    printf("gens=%u N=%u\n", NG, N);

    seen = malloc((size_t)SEEN_SIZE * sizeof(int32_t));
    memset(seen, 0xFF, (size_t)SEEN_SIZE * sizeof(int32_t));
    type_slot = malloc(TYPE_SIZE * sizeof(int32_t));
    memset(type_slot, 0xFF, TYPE_SIZE * sizeof(int32_t));
    tvis = malloc(N);
    tlens = malloc((size_t)N * 4);
    uint8_t *tbuf = malloc(4 + (size_t)N * 4);
    if (!seen || !type_slot || !tvis || !tlens || !tbuf) die("alloc failed");

    uint32_t *ident = malloc((size_t)N * 4);
    for (uint32_t i = 0; i < N; i++) ident[i] = i;
    if (!seen_insert(ident)) die("identity insert");
    free(ident);
    uint32_t typelen = type_serialize(store, tbuf);
    intern_type(tbuf, typelen);

    uint32_t capf = 1024, nf = 1;
    uint32_t *front = malloc((size_t)capf * 4);
    front[0] = 0;
    uint32_t capn = 1024, nn = 0;
    uint32_t *next = malloc((size_t)capn * 4);
    int *newt = malloc((size_t)capn * sizeof(int));
    int *tsorted = malloc((size_t)capn * sizeof(int));
    uint32_t *y = malloc((size_t)N * 4);
    if (!front || !next || !newt || !tsorted || !y) die("front alloc");

    for (int R = 1; R <= RMAX; R++) {
        nn = 0;
        for (uint32_t fi = 0; fi < nf; fi++) {
            uint32_t fi_idx = front[fi];
            for (uint32_t g = 0; g < 2 * NG; g++) {
                uint32_t *x = store + (size_t)fi_idx * N;
                uint32_t *gg = (g < NG) ? G[g] : Gi[g - NG];
                for (uint32_t i = 0; i < N; i++) y[i] = x[gg[i]];
                if (seen_insert(y)) {
                    typelen = type_serialize(y, tbuf);
                    int tid = intern_type(tbuf, typelen);
                    if (nn == capn) {
                        capn *= 2;
                        next = realloc(next, (size_t)capn * 4);
                        newt = realloc(newt, (size_t)capn * sizeof(int));
                        tsorted = realloc(tsorted, (size_t)capn * sizeof(int));
                        if (!next || !newt || !tsorted) die("next realloc");
                    }
                    next[nn] = (uint32_t)(store_n - 1);
                    newt[nn] = tid;
                    nn++;
                }
            }
        }
        uint32_t *t = front; front = next; next = t;
        uint32_t tc = capf; capf = capn; capn = tc;
        nf = nn;
        memcpy(tsorted, newt, (size_t)nn * sizeof(int));
        qsort(tsorted, nn, sizeof(int), cmp_int);
        uint32_t spheretypes = 0;
        for (uint32_t i = 0; i < nn; i++)
            if (i == 0 || tsorted[i] != tsorted[i - 1]) spheretypes++;
        printf("R=%d ball=%zu types=%u spheretypes=%u maxfib=%llu\n",
               R, store_n, ntype, spheretypes, (unsigned long long)max_fiber);
        fflush(stdout);
        if (nf == 0) break;
    }
    return 0;
}
