/* Exact-class C core for the Sz8-Sz8 tower.
 *
 * Loads the Sz(8) class table (65-byte permutations plus class ids)
 * and the two tower generators on 4225 points, BFS the ball, and
 * interns the exact invariant
 *
 *   ( class(top), sorted multiset of (cycle length, class(product)) )
 *
 * in a hash table, so distinct invariants and maximum fibers are
 * counted exactly.  The serialization sorts pairs by class id, and
 * the ids are assigned in the Python label order, so the C invariant
 * partition matches the Python census.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define M 65
#define SEEN_BITS 22
#define SEEN_SIZE (1u << SEEN_BITS)
#define SEEN_MASK (SEEN_SIZE - 1)
#define CLS_SIZE (1u << 16)
#define CLS_MASK (CLS_SIZE - 1)
#define INV_SIZE (1u << 20)
#define INV_MASK (INV_SIZE - 1)

static uint32_t N;
static uint32_t *G[2], *Gi[2];

static uint32_t ncls;
static uint8_t *cls_perm, *cls_lab;
static int32_t *cls_slot;

static uint32_t *store;
static size_t store_cap, store_n;
static int32_t *seen;

typedef struct {
    uint64_t hash;
    uint32_t len;
    uint64_t count;
    uint8_t *bytes;
} Inv;
static Inv *invs;
static uint32_t inv_n, inv_cap;
static int32_t *inv_slot;
static uint64_t max_fiber;

static int32_t *type_slot;
typedef struct { uint64_t hash; uint32_t len; uint8_t *bytes; } Type;
static Type *types;
static uint32_t ntype, captype;
static uint8_t *tvis;
static uint16_t *tlens;

static void die(const char *s) { fprintf(stderr, "%s\n", s); exit(1); }

static uint64_t hash_bytes(const void *p, size_t len) {
    const uint8_t *b = (const uint8_t *)p;
    uint64_t h = 1469598103934665603ULL;
    for (size_t i = 0; i < len; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

static uint8_t *read_file(const char *path, size_t *len) {
    FILE *f = fopen(path, "rb");
    if (!f) die("open failed");
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc((size_t)s);
    if (!b) die("malloc failed");
    if (fread(b, 1, (size_t)s, f) != (size_t)s) die("read failed");
    fclose(f);
    *len = (size_t)s;
    return b;
}

static void cls_insert(uint32_t e) {
    uint64_t h = hash_bytes(cls_perm + (size_t)e * M, M);
    uint32_t s = (uint32_t)h & CLS_MASK;
    while (cls_slot[s] >= 0) s = (s + 1) & CLS_MASK;
    cls_slot[s] = (int32_t)e;
}

static int cls_lookup(const uint32_t *perm) {
    uint8_t key[M];
    for (int i = 0; i < M; i++) key[i] = (uint8_t)perm[i];
    uint64_t h = hash_bytes(key, M);
    uint32_t s = (uint32_t)h & CLS_MASK;
    while (cls_slot[s] >= 0) {
        if (memcmp(cls_perm + (size_t)cls_slot[s] * M, key, M) == 0)
            return cls_lab[cls_slot[s]];
        s = (s + 1) & CLS_MASK;
    }
    die("class lookup failed");
    return -1;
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
        store_cap = store_cap ? store_cap * 2 : 1024;
        store = realloc(store, store_cap * (size_t)N * 4);
        if (!store) die("store realloc failed");
    }
    memcpy(store + store_n * N, p, (size_t)N * 4);
    seen[s] = (int32_t)store_n;
    store_n++;
    return 1;
}

static void intern_inv(const uint8_t *buf, uint32_t len) {
    uint64_t h = hash_bytes(buf, len);
    uint32_t s = (uint32_t)h & INV_MASK;
    while (inv_slot[s] >= 0) {
        Inv *e = &invs[inv_slot[s]];
        if (e->len == len && e->hash == h && memcmp(e->bytes, buf, len) == 0) {
            e->count++;
            if (e->count > max_fiber) max_fiber = e->count;
            return;
        }
        s = (s + 1) & INV_MASK;
    }
    if (inv_n == inv_cap) {
        inv_cap = inv_cap ? inv_cap * 2 : 1024;
        invs = realloc(invs, inv_cap * sizeof(Inv));
        if (!invs) die("inv realloc failed");
    }
    Inv *e = &invs[inv_n];
    e->hash = h;
    e->len = len;
    e->count = 1;
    e->bytes = malloc(len);
    if (!e->bytes) die("inv bytes malloc failed");
    memcpy(e->bytes, buf, len);
    inv_slot[s] = (int32_t)inv_n;
    inv_n++;
    if (max_fiber < 1) max_fiber = 1;
}

static int cmp_u16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}

static uint32_t type_serialize(const uint32_t *p, uint8_t *buf) {
    memset(tvis, 0, N);
    uint32_t c = 0;
    for (uint32_t i = 0; i < N; i++) {
        if (tvis[i]) continue;
        uint32_t l = 0, j = i;
        while (!tvis[j]) { tvis[j] = 1; j = p[j]; l++; }
        tlens[c++] = (uint16_t)l;
    }
    qsort(tlens, c, sizeof(uint16_t), cmp_u16);
    uint32_t *hdr = (uint32_t *)buf;
    hdr[0] = c;
    memcpy(buf + 4, tlens, (size_t)c * 2);
    return 4 + c * 2;
}

static void intern_type(const uint8_t *buf, uint32_t len) {
    uint64_t h = hash_bytes(buf, len);
    uint32_t s = (uint32_t)h & INV_MASK;
    while (type_slot[s] >= 0) {
        Type *e = &types[type_slot[s]];
        if (e->len == len && e->hash == h && memcmp(e->bytes, buf, len) == 0)
            return;
        s = (s + 1) & INV_MASK;
    }
    if (ntype == captype) {
        captype = captype ? captype * 2 : 1024;
        types = realloc(types, captype * sizeof(Type));
        if (!types) die("types realloc failed");
    }
    Type *e = &types[ntype];
    e->hash = h;
    e->len = len;
    e->bytes = malloc(len);
    if (!e->bytes) die("type bytes malloc failed");
    memcpy(e->bytes, buf, len);
    type_slot[s] = (int32_t)ntype;
    ntype++;
}

static void compute_inv(const uint32_t *p, uint8_t *buf, uint32_t *blen) {
    uint32_t top[M];
    for (int u = 0; u < M; u++) top[u] = p[u * M] / M;
    int cl1 = cls_lookup(top);
    uint8_t vis[M];
    memset(vis, 0, M);
    uint32_t plen[M], pcl[M];
    int np = 0;
    uint32_t prod[M], tmp[M];
    for (int u0 = 0; u0 < M; u0++) {
        if (vis[u0]) continue;
        uint32_t cyc[M];
        int L = 0, u = u0;
        while (!vis[u]) { vis[u] = 1; cyc[L++] = (uint32_t)u; u = top[u]; }
        for (int k = 0; k < M; k++) prod[k] = (uint32_t)k;
        for (int j = 0; j < L; j++) {
            uint32_t uu = cyc[j], base = top[uu] * M, ub = uu * M;
            for (int k = 0; k < M; k++) tmp[k] = p[ub + prod[k]] - base;
            memcpy(prod, tmp, M * 4);
        }
        plen[np] = (uint32_t)L;
        pcl[np] = (uint32_t)cls_lookup(prod);
        np++;
    }
    for (int i = 0; i < np; i++)
        for (int j = i + 1; j < np; j++)
            if (plen[j] < plen[i] || (plen[j] == plen[i] && pcl[j] < pcl[i])) {
                uint32_t t = plen[i]; plen[i] = plen[j]; plen[j] = t;
                t = pcl[i]; pcl[i] = pcl[j]; pcl[j] = t;
            }
    uint32_t *w = (uint32_t *)buf;
    w[0] = (uint32_t)cl1;
    w[1] = (uint32_t)np;
    for (int i = 0; i < np; i++) {
        w[2 + 2 * i] = plen[i];
        w[3 + 2 * i] = pcl[i];
    }
    *blen = (uint32_t)((2 + 2 * np) * 4);
}

int main(int argc, char **argv) {
    int RMAX = argc > 1 ? atoi(argv[1]) : 5;
    size_t clen;
    uint8_t *cb = read_file("/tmp/fam/sz8_classes.bin", &clen);
    ncls = *(uint32_t *)cb;
    cls_perm = malloc((size_t)ncls * M);
    cls_lab = malloc(ncls);
    for (uint32_t e = 0; e < ncls; e++) {
        memcpy(cls_perm + (size_t)e * M, cb + 4 + (size_t)e * (M + 1), M);
        cls_lab[e] = cb[4 + (size_t)e * (M + 1) + M];
    }
    free(cb);
    cls_slot = malloc(CLS_SIZE * sizeof(int32_t));
    memset(cls_slot, 0xFF, CLS_SIZE * sizeof(int32_t));
    for (uint32_t e = 0; e < ncls; e++) cls_insert(e);

    size_t tlen;
    uint8_t *tb = read_file("/tmp/fam/sz8_sz8_tower.bin", &tlen);
    N = *(uint32_t *)tb;
    if (N != (uint32_t)M * M) die("unexpected tower degree");
    G[0] = (uint32_t *)(tb + 4);
    G[1] = (uint32_t *)(tb + 4 + (size_t)N * 4);
    for (int g = 0; g < 2; g++) {
        Gi[g] = malloc((size_t)N * 4);
        for (uint32_t i = 0; i < N; i++) Gi[g][G[g][i]] = i;
    }

    seen = malloc((size_t)SEEN_SIZE * sizeof(int32_t));
    memset(seen, 0xFF, (size_t)SEEN_SIZE * sizeof(int32_t));
    inv_slot = malloc(INV_SIZE * sizeof(int32_t));
    memset(inv_slot, 0xFF, INV_SIZE * sizeof(int32_t));
    type_slot = malloc(INV_SIZE * sizeof(int32_t));
    memset(type_slot, 0xFF, INV_SIZE * sizeof(int32_t));
    tvis = malloc(N);
    tlens = malloc((size_t)N * sizeof(uint16_t));
    uint8_t *tbuf = malloc(4 + (size_t)N * 2);
    if (!tvis || !tlens || !tbuf) die("type alloc failed");

    uint32_t *ident = malloc((size_t)N * 4);
    for (uint32_t i = 0; i < N; i++) ident[i] = i;
    if (!seen_insert(ident)) die("identity insert failed");
    free(ident);

    uint8_t buf[(2 + 2 * M) * 4];
    uint32_t blen;
    compute_inv(store, buf, &blen);
    intern_inv(buf, blen);
    uint32_t typelen = type_serialize(store, tbuf);
    intern_type(tbuf, typelen);

    uint32_t capf = 1024, nf = 1;
    uint32_t *front = malloc((size_t)capf * 4);
    front[0] = 0;
    uint32_t capn = 1024, nn = 0;
    uint32_t *next = malloc((size_t)capn * 4);
    uint32_t *y = malloc((size_t)N * 4);
    if (!front || !next || !y) die("front alloc failed");

    for (int R = 1; R <= RMAX; R++) {
        nn = 0;
        for (uint32_t fi = 0; fi < nf; fi++) {
            uint32_t fi_idx = front[fi];
            for (int g = 0; g < 4; g++) {
                /* recompute x: seen_insert may realloc the store */
                uint32_t *x = store + (size_t)fi_idx * N;
                uint32_t *gg = (g == 0) ? G[0] : (g == 1) ? G[1] : (g == 2) ? Gi[0] : Gi[1];
                for (uint32_t i = 0; i < N; i++) y[i] = x[gg[i]];
                if (seen_insert(y)) {
                    compute_inv(y, buf, &blen);
                    intern_inv(buf, blen);
                    typelen = type_serialize(y, tbuf);
                    intern_type(tbuf, typelen);
                    if (nn == capn) {
                        capn *= 2;
                        next = realloc(next, (size_t)capn * 4);
                        if (!next) die("next realloc failed");
                    }
                    next[nn++] = (uint32_t)(store_n - 1);
                }
            }
        }
        uint32_t *t = front; front = next; next = t;
        uint32_t tc = capf; capf = capn; capn = tc;
        nf = nn;
        printf("R=%d ball=%zu inv=%u types=%u maxfiber=%llu\n",
               R, store_n, inv_n, ntype, (unsigned long long)max_fiber);
        fflush(stdout);
        if (nf == 0) break;
    }
    return 0;
}
