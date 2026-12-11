/****************************************************************************
**
**  section_profile.c
**
**  Streaming enumeration of normalized sections of a finite extension
**  1 -> N -> E -> Q -> 1, with the cocycle profile of every section.
**
**  The GAP level wrapper SectionProfileC builds the multiplication table of
**  E, the class-id table of centralizer sizes, the fibers of E over Q, and
**  the multiplication table of Q.  This kernel streams through all tuples of
**  fiber elements with an odometer, so it never materializes the Cartesian
**  product of the fibers.
**
**  The C function is registered as _SectionProfileC and takes one argument,
**  a plain list with eleven entries:
**
**    1  mult     flat nE*nE list, mult[i*nE+j] is the index of e_i*e_j
**    2  inv      list of nE indices, inv[i] is the index of e_i^-1
**    3  cls      list of nE class ids, cls[i] is the id of |C_E(e_i)|
**    4  fibers   list of nQ-1 lists of indices of E, over Q\{1}
**    5  qmul     flat nQ*nQ list of indices of Q
**    6  idpos    index of the identity element of E
**    7  limit    maximum number of sections to enumerate, 0 for all
**    8  nE       order of E
**    9  nQ       order of Q
**   10  nIds     number of distinct centralizer-size ids
**   11  stopOne  if true, stop as soon as a section with one cocycle
**                value has been found
**
**  The entries of Q are indexed with the identity first.  The return value
**  is a record with components minDistinct, minimizingSections,
**  sectionsEvaluated, totalSections, bestProfile, and complete.
**
**  This file is part of geometry_cohomology_gap.
*/

#include "gap_all.h"

#include <stdlib.h>

static Int ReadSmallInt(Obj list, Int pos, Int lo, Int hi, const Char * what)
{
    Obj elt = ELM_LIST(list, pos);
    Int val;

    if (!IS_INTOBJ(elt)) {
        ErrorMayQuit("SectionProfileC: %s must contain small integers",
                     (Int)what, 0);
    }
    val = INT_INTOBJ(elt);
    if (val < lo || val > hi) {
        ErrorMayQuit("SectionProfileC: entry of %s out of range",
                     (Int)what, 0);
    }
    return val;
}

static Obj Func_SectionProfileC(Obj self, Obj args)
{
    Obj  multO, invO, clsO, fibersO, qmulO;
    Int  nE, nQ, nIds, idpos, limit, stopOne;
    Int  nf, i, j, a, b, p, x, y, z, xy, v, c, countD, countP, best;
    Int *mult, *inv, *cls, *qm, *s, *fiblen, *fiboff, *fibs;
    Int *cnt, *bestCnt, *markE, *touchedE, *touchedC, *hist;
    unsigned long long total, evaluated, cap, countBest;
    Int  complete;
    Obj  res, prof;

    if (!IS_LIST(args) || LEN_LIST(args) != 11) {
        ErrorMayQuit("SectionProfileC: expected a list of length 11", 0, 0);
    }

    multO   = ELM_LIST(args, 1);
    invO    = ELM_LIST(args, 2);
    clsO    = ELM_LIST(args, 3);
    fibersO = ELM_LIST(args, 4);
    qmulO   = ELM_LIST(args, 5);

    nE      = ReadSmallInt(args, 8, 1, 1000000000, "nE");
    nQ      = ReadSmallInt(args, 9, 1, 1000000000, "nQ");
    nIds    = ReadSmallInt(args, 10, 1, 1000000000, "nIds");
    idpos   = ReadSmallInt(args, 6, 1, nE, "idpos");
    limit   = ReadSmallInt(args, 7, 0, 1000000000, "limit");
    stopOne = ReadSmallInt(args, 11, 0, 1, "stopOne");

    if (!IS_LIST(multO) || LEN_LIST(multO) != nE * nE) {
        ErrorMayQuit("SectionProfileC: mult must have length nE^2", 0, 0);
    }
    if (!IS_LIST(invO) || LEN_LIST(invO) != nE) {
        ErrorMayQuit("SectionProfileC: inv must have length nE", 0, 0);
    }
    if (!IS_LIST(clsO) || LEN_LIST(clsO) != nE) {
        ErrorMayQuit("SectionProfileC: cls must have length nE", 0, 0);
    }
    if (!IS_LIST(fibersO) || LEN_LIST(fibersO) != nQ - 1) {
        ErrorMayQuit("SectionProfileC: fibers must have length nQ-1", 0, 0);
    }
    if (!IS_LIST(qmulO) || LEN_LIST(qmulO) != nQ * nQ) {
        ErrorMayQuit("SectionProfileC: qmul must have length nQ^2", 0, 0);
    }

    mult = malloc((size_t)nE * (size_t)nE * sizeof(Int));
    inv  = malloc((size_t)nE * sizeof(Int));
    cls  = malloc((size_t)nE * sizeof(Int));
    qm   = malloc((size_t)nQ * (size_t)nQ * sizeof(Int));
    s    = malloc((size_t)nQ * sizeof(Int));
    fiblen = malloc((size_t)(nQ - 1) * sizeof(Int));
    fiboff = malloc((size_t)(nQ - 1) * sizeof(Int));
    cnt      = calloc((size_t)nIds, sizeof(Int));
    bestCnt  = malloc((size_t)nIds * sizeof(Int));
    markE    = calloc((size_t)nE, sizeof(Int));
    touchedE = malloc((size_t)nE * sizeof(Int));
    touchedC = malloc((size_t)nIds * sizeof(Int));
    hist = calloc((size_t)nE, sizeof(Int));
    if (mult == 0 || inv == 0 || cls == 0 || qm == 0 || s == 0 ||
        fiblen == 0 || fiboff == 0 || cnt == 0 || bestCnt == 0 ||
        markE == 0 || touchedE == 0 || touchedC == 0 || hist == 0) {
        ErrorMayQuit("SectionProfileC: out of memory", 0, 0);
    }

    for (i = 0; i < nE * nE; i++) {
        mult[i] = ReadSmallInt(multO, i + 1, 1, nE, "mult") - 1;
    }
    for (i = 0; i < nE; i++) {
        inv[i] = ReadSmallInt(invO, i + 1, 1, nE, "inv") - 1;
        cls[i] = ReadSmallInt(clsO, i + 1, 1, nIds, "cls") - 1;
    }
    for (i = 0; i < nQ * nQ; i++) {
        qm[i] = ReadSmallInt(qmulO, i + 1, 1, nQ, "qmul") - 1;
    }

    nf = nQ - 1;
    {
        Int off = 0;
        for (i = 0; i < nf; i++) {
            Obj f = ELM_LIST(fibersO, i + 1);
            Int len;
            if (!IS_LIST(f)) {
                ErrorMayQuit("SectionProfileC: each fiber must be a list",
                             0, 0);
            }
            len = LEN_LIST(f);
            fiblen[i] = len;
            fiboff[i] = off;
            off += len;
        }
        fibs = malloc((size_t)(off > 0 ? off : 1) * sizeof(Int));
        if (fibs == 0) {
            ErrorMayQuit("SectionProfileC: out of memory", 0, 0);
        }
        for (i = 0; i < nf; i++) {
            Obj f = ELM_LIST(fibersO, i + 1);
            for (j = 0; j < fiblen[i]; j++) {
                fibs[fiboff[i] + j] =
                    ReadSmallInt(f, j + 1, 1, nE, "fiber") - 1;
            }
        }
    }

    total = 1;
    for (i = 0; i < nf; i++) {
        if (fiblen[i] == 0) {
            total = 0;
            break;
        }
        if (total > ((unsigned long long)-1) / (unsigned long long)fiblen[i]) {
            total = (unsigned long long)-1;
        }
        else {
            total *= (unsigned long long)fiblen[i];
        }
    }

    cap = (limit > 0) ? (unsigned long long)limit : (unsigned long long)-1;
    if (total < cap) {
        cap = total;
    }

    best = -1;
    countBest = 0;
    evaluated = 0;
    complete = 0;

    if (total > 0) {
        Int *digits = calloc((size_t)(nf > 0 ? nf : 1), sizeof(Int));
        if (digits == 0) {
            ErrorMayQuit("SectionProfileC: out of memory", 0, 0);
        }

        for (;;) {
            for (i = 0; i < nQ; i++) {
                s[i] = idpos - 1;
            }
            for (i = 0; i < nf; i++) {
                s[i + 1] = fibs[fiboff[i] + digits[i]];
            }

            countD = 1;
            countP = 1;
            markE[idpos - 1] = 1;
            touchedE[0] = idpos - 1;
            cnt[cls[idpos - 1]] = 2 * nQ - 1;
            touchedC[0] = cls[idpos - 1];

            for (a = 1; a < nQ; a++) {
                for (b = 1; b < nQ; b++) {
                    p = qm[a * nQ + b];
                    x = s[a];
                    y = s[b];
                    z = s[p];
                    xy = mult[x * nE + y];
                    v = mult[xy * nE + inv[z]];
                    hist[v]++;
                    if (markE[v] == 0) {
                        markE[v] = 1;
                        touchedE[countD++] = v;
                    }
                    c = cls[v];
                    if (cnt[c] == 0) {
                        touchedC[countP++] = c;
                    }
                    cnt[c]++;
                }
            }

            if (best < 0 || countD < best) {
                best = countD;
                countBest = 1;
                for (i = 0; i < nIds; i++) {
                    bestCnt[i] = cnt[i];
                }
            }
            else if (countD == best) {
                countBest++;
            }

            for (i = 0; i < countD; i++) {
                markE[touchedE[i]] = 0;
            }
            for (i = 0; i < countP; i++) {
                cnt[touchedC[i]] = 0;
            }

            evaluated++;
            if (stopOne && best == 1) {
                complete = 0;
                break;
            }
            if (evaluated >= cap) {
                complete = (evaluated == total);
                break;
            }

            j = nf - 1;
            while (j >= 0) {
                digits[j]++;
                if (digits[j] < fiblen[j]) {
                    break;
                }
                digits[j] = 0;
                j--;
            }
            if (j < 0) {
                complete = 1;
                break;
            }
        }
        free(digits);
    }

    {
        Obj histList = NEW_PLIST(T_PLIST_CYC, nE);
        SET_LEN_PLIST(histList, nE);
        for (i = 0; i < nE; i++) {
            SET_ELM_PLIST(histList, i + 1, INTOBJ_INT(hist[i]));
        }
        res = NEW_PREC(0);
        AssPRec(res, RNamName("cocycleHistogram"), histList);
    }
    AssPRec(res, RNamName("minDistinct"), INTOBJ_INT(best));
    if (countBest > (unsigned long long)1152921504606846976ULL) {
        AssPRec(res, RNamName("minimizingSections"), Fail);
    }
    else {
        AssPRec(res, RNamName("minimizingSections"), INTOBJ_INT((Int)countBest));
    }
    if (evaluated > (unsigned long long)1152921504606846976ULL) {
        AssPRec(res, RNamName("sectionsEvaluated"), Fail);
    }
    else {
        AssPRec(res, RNamName("sectionsEvaluated"), INTOBJ_INT((Int)evaluated));
    }
    if (total > (unsigned long long)1152921504606846976ULL) {
        AssPRec(res, RNamName("totalSections"), Fail);
    }
    else {
        AssPRec(res, RNamName("totalSections"), INTOBJ_INT((Int)total));
    }
    prof = NEW_PLIST(T_PLIST_CYC, nIds);
    SET_LEN_PLIST(prof, nIds);
    for (i = 0; i < nIds; i++) {
        SET_ELM_PLIST(prof, i + 1, INTOBJ_INT(bestCnt[i]));
    }
    AssPRec(res, RNamName("bestProfile"), prof);
    AssPRec(res, RNamName("complete"), complete ? True : False);

    free(mult);
    free(inv);
    free(cls);
    free(qm);
    free(s);
    free(fiblen);
    free(fiboff);
    free(fibs);
    free(cnt);
    free(bestCnt);
    free(markE);
    free(touchedE);
    free(touchedC);
    free(hist);

    return res;
}

static StructGVarFunc GVarFuncs[] = {
    GVAR_FUNC(_SectionProfileC, 1, "args"),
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
    .name = "geometry_cohomology_gap",
    .initKernel = InitKernel,
    .initLibrary = InitLibrary,
};

StructInitInfo * Init__Dynamic(void)
{
    return &module;
}
