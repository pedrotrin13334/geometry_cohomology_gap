#!/usr/bin/env python3
"""ctypes wrapper around automata_core.c.

The C core computes level permutations, enumerates level groups with an
order cap, and counts conjugacy classes with an early abort at a class
cap.  Automata are processed in parallel with OpenMP.

Status codes returned by evaluate_level_batch:
    0  exact order and class number
   -1  group order exceeded the cap, GAP fallback recommended
   -2  class count exceeded the cap, the atom can be dropped
   -3  allocation failure, GAP fallback recommended
   -4  degree exceeds 65535, GAP fallback recommended

Usage:
    python3 -I automata_c.py selftest
"""

import ctypes
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
SRC = os.path.join(HERE, "automata_core.c")
LIB = os.path.join(HERE, "automata_core.so")
_lib = None


def build(force=False):
    if not os.path.exists(SRC):
        raise RuntimeError("missing %s" % SRC)
    if (not force and os.path.exists(LIB)
            and os.path.getmtime(LIB) >= os.path.getmtime(SRC)):
        return LIB
    base = ["gcc", "-O3", "-march=native", "-fPIC", "-shared",
            SRC, "-o", LIB, "-lm"]
    try:
        subprocess.run(base + ["-fopenmp"], check=True,
                       capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        subprocess.run(base, check=True, capture_output=True)
    return LIB


def load():
    global _lib
    if _lib is not None:
        return _lib
    build()
    lib = ctypes.CDLL(LIB)
    lib.evaluate_level_batch.restype = ctypes.c_int
    lib.evaluate_level_batch.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int,
        ctypes.c_longlong, ctypes.c_longlong, ctypes.c_int,
        ctypes.POINTER(ctypes.c_longlong),
        ctypes.POINTER(ctypes.c_longlong),
        ctypes.POINTER(ctypes.c_longlong),
        ctypes.POINTER(ctypes.c_longlong),
        ctypes.POINTER(ctypes.c_int)]
    lib.level_perms_export.restype = ctypes.c_int
    lib.level_perms_export.argtypes = [
        ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.POINTER(ctypes.c_ushort)]
    lib.level_perms_export_subset.restype = ctypes.c_int
    lib.level_perms_export_subset.argtypes = [
        ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_ushort)]
    _lib = lib
    return lib


def _flatten(q, d, tables):
    count = len(tables)
    nint = count * d * q
    trans_flat = (ctypes.c_int * nint)()
    out_flat = (ctypes.c_int * nint)()
    for a, (trans, out) in enumerate(tables):
        base = a * d * q
        for s in range(d):
            for x in range(q):
                trans_flat[base + s * q + x] = int(trans[s][x])
                out_flat[base + s * q + x] = int(out[s][x])
    return trans_flat, out_flat


def _evaluate_level_batch(q, d, tables, n, max_order, max_classes,
                          threads=0, ngens=None):
    count = len(tables)
    if count == 0:
        return 0, None, None, None, None, None
    if ngens is None:
        ngens = d
    ngens = max(1, min(int(ngens), d))
    lib = load()
    trans_flat, out_flat = _flatten(q, d, tables)
    orders = (ctypes.c_longlong * count)()
    classes = (ctypes.c_longlong * count)()
    central = (ctypes.c_longlong * count)()
    maxclass = (ctypes.c_longlong * count)()
    status = (ctypes.c_int * count)()
    lib.evaluate_level_batch(q, d, ngens, trans_flat, out_flat, n, count,
                             int(max_order), int(max_classes),
                             int(threads), orders, classes, central,
                             maxclass, status)
    return count, orders, classes, central, maxclass, status


def evaluate_level_batch(q, d, tables, n, max_order, max_classes,
                         threads=0, ngens=None):
    """Exact level data for a list of (trans, out) table pairs.

    Only the first ngens states generate the group.  The default uses
    all d states; a structured large machine can set ngens small and
    keep the remaining states as sections.  Returns (order, classes,
    status) triples.
    """
    count, orders, classes, central, maxclass, status = \
        _evaluate_level_batch(q, d, tables, n, max_order, max_classes,
                              threads, ngens)
    if count == 0:
        return []
    return [(int(orders[i]), int(classes[i]), int(status[i]))
            for i in range(count)]


def evaluate_level_batch_full(q, d, tables, n, max_order, max_classes,
                              threads=0, ngens=None):
    """Like evaluate_level_batch, but also returns the central classes
    and the maximum class size: (order, classes, central, maxclass,
    status)."""
    count, orders, classes, central, maxclass, status = \
        _evaluate_level_batch(q, d, tables, n, max_order, max_classes,
                              threads, ngens)
    if count == 0:
        return []
    return [(int(orders[i]), int(classes[i]), int(central[i]),
             int(maxclass[i]), int(status[i])) for i in range(count)]


def level_perms(q, d, trans, out, n):
    """The d level-n permutations as image lists (validation helper)."""
    deg = q ** n
    if deg > 65535:
        raise ValueError("degree exceeds uint16")
    lib = load()
    t = (ctypes.c_int * (d * q))()
    o = (ctypes.c_int * (d * q))()
    for s in range(d):
        for x in range(q):
            t[s * q + x] = int(trans[s][x])
            o[s * q + x] = int(out[s][x])
    buf = (ctypes.c_ushort * (d * deg))()
    rc = lib.level_perms_export(q, d, t, o, n, buf)
    if rc != 0:
        raise RuntimeError("level_perms failed with %d" % rc)
    return [[int(buf[s * deg + i]) for i in range(deg)]
            for s in range(d)]


def level_perms_subset(q, d, trans, out, n, ngens):
    """The first ngens level-n permutations, without materializing all
    d states in Python.  Used for the GAP level quotients at the uint16
    degree boundary."""
    deg = q ** n
    if deg > 65535:
        raise ValueError("degree exceeds uint16")
    lib = load()
    t = (ctypes.c_int * (d * q))()
    o = (ctypes.c_int * (d * q))()
    for s in range(d):
        for x in range(q):
            t[s * q + x] = int(trans[s][x])
            o[s * q + x] = int(out[s][x])
    buf = (ctypes.c_ushort * (ngens * deg))()
    rc = lib.level_perms_export_subset(q, d, t, o, n, int(ngens), buf)
    if rc != 0:
        raise RuntimeError("level_perms_subset failed with %d" % rc)
    return [[int(buf[s * deg + i]) for i in range(deg)]
            for s in range(ngens)]


def max_order_for(deg, threads=0, total_budget=1 << 30,
                  order_cap=1000000):
    """An order cap that keeps the per-thread memory bounded."""
    t = threads if threads and threads > 0 else (os.cpu_count() or 1)
    per = max(1, total_budget // t)
    cap = per // (2 * deg + 24)
    return max(1000, min(order_cap, cap))


def selftest():
    import automata
    ok = True
    # Level permutations against the Python engine.
    for aut in (automata.odometer(2), automata.grigorchuk()):
        for n in (1, 2, 3):
            py = aut.level_perms(n)
            cc = level_perms(aut.q, aut.d, aut.trans, aut.out, n)
            for s in range(aut.d):
                if py[s] != cc[s]:
                    print("FAIL level perms q=%d d=%d n=%d state=%d"
                          % (aut.q, aut.d, n, s))
                    ok = False
    # Odometer: cyclic of order q^n.
    for q in (2, 3):
        a = automata.odometer(q)
        for n in range(1, 9):
            got = evaluate_level_batch(q, a.d, [(a.trans, a.out)], n,
                                       1 << 20, 10 ** 9)
            order, classes, status = got[0]
            expect = q ** n
            if status != 0 or order != expect or classes != expect:
                print("FAIL odometer q=%d n=%d got=%s expect %d"
                      % (q, n, got[0], expect))
                ok = False
    # Grigorchuk reference.
    g = automata.grigorchuk()
    ref = [(2, 2), (8, 5), (128, 20), (4096, 61), (4194304, 619)]
    for n in range(1, 6):
        got = evaluate_level_batch(2, g.d, [(g.trans, g.out)], n,
                                   1 << 23, 10 ** 9)
        order, classes, status = got[0]
        if (status, order, classes) != (0,) + ref[n - 1]:
            print("FAIL grigorchuk n=%d got=%s expect %s"
                  % (n, got[0], ref[n - 1]))
            ok = False
    print("automata_c selftest", "PASS" if ok else "FAIL")
    return ok


def main(argv):
    if len(argv) > 1 and argv[1] == "selftest":
        return 0 if selftest() else 1
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
