#!/usr/bin/env python3
"""Generate the cached class representatives of A6 wr A6.

The 2,744 representatives are the input to both the base-element
formula and the non-base GAP profile.  They are written once to
a6_parallel/classes.tsv and reused by every later step.

Usage: python3 -u a6_classgen.py
"""

import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "a6_parallel")
CLASSES = os.path.join(WORK, "classes.tsv")


def read_joined(path):
    out = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        out.append(buf + line)
        buf = ""
    if buf:
        out.append(buf)
    return out


def classes_complete():
    if not os.path.exists(CLASSES):
        return False
    for line in read_joined(CLASSES):
        if line.startswith("CLASSDONE"):
            return int(line.split("\t")[1]) == 2744
    return False


def main():
    if classes_complete():
        print("class representatives already cached in %s" % CLASSES)
        return
    os.makedirs(WORK, exist_ok=True)
    if os.path.exists(CLASSES):
        os.remove(CLASSES)
    script = os.path.join(WORK, "classgen.g")
    text = """A6 := AlternatingGroup(6);;
G := WreathProduct(A6, A6);;
cls := ConjugacyClasses(G);;
for i in [1 .. Length(cls)] do
  g := Representative(cls[i]);;
  AppendTo("%s", "CLASS\\t", String(i), "\\t",
           JoinStringsWithSeparator(List(ListPerm(g, 36), String), ","),
           "\\n");;
od;;
AppendTo("%s", "CLASSDONE\\t", String(Length(cls)), "\\n");;
QUIT;
""" % (CLASSES, CLASSES)
    with open(script, "w") as fh:
        fh.write(text)
    print("enumerating the 2744 class representatives ...", flush=True)
    with open(os.path.join(WORK, "classgen.log"), "w") as log:
        subprocess.run(["nice", "-n", "10", "timeout", "3600",
                        "gap", "-q", "-b", script],
                       stdout=log, stderr=subprocess.STDOUT, check=False)
    if not classes_complete():
        raise SystemExit("class representative enumeration failed")
    print("wrote", CLASSES)


if __name__ == "__main__":
    main()
