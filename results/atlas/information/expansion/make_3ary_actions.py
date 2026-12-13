#!/usr/bin/env python3
"""Generate ACT lines for the 648 sibling and the Gupta-Sidki GS(3) group."""
import itertools, json, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
LETTERS = (0, 1, 2)

def apply_sibling(letter, word):
    if not word:
        return ()
    x, rest = word[0], word[1:]
    sigma_a = [2, 0, 1]   # (1 3 2)
    sigma_b = [1, 0, 2]   # (1 2)
    if letter == "a":
        return (sigma_a[x],) + apply_sibling("a" if x == 0 else "b", rest)
    if letter == "b":
        return (sigma_b[x],) + apply_sibling("a" if x == 0 else "b", rest)
    raise ValueError(letter)

def apply_gs3(letter, word):
    if letter == "1":
        return word
    if not word:
        return ()
    x, rest = word[0], word[1:]
    sigma_a = [1, 2, 0]   # (1 2 3)
    if letter == "a":
        return (sigma_a[x],) + apply_gs3("1", rest)
    if letter == "b":
        sec = ["a", "1", "b"][x]
        return (x,) + (rest if sec == "1" else apply_gs3(sec, rest))
    raise ValueError(letter)

def level_perm(apply, letter, n):
    leaves = list(itertools.product(LETTERS, repeat=n))
    index = {w: i for i, w in enumerate(leaves)}
    return [index[apply(letter, w)] + 1 for w in leaves]

def act_lines(name, apply, n_max):
    lines, info = [], []
    for n in range(1, n_max + 1):
        for gi, letter in enumerate(("a", "b"), start=1):
            perm = level_perm(apply, letter, n)
            lines.append(f"ACT\t{name}\t3\t{n}\t{gi}\t" + ",".join(map(str, perm)))
        info.append((name, n, len(level_perm(apply, "a", n))))
    return lines, info

def check_gap(name, apply, levels, path):
    body = []
    for n in levels:
        p1 = level_perm(apply, "a", n); p2 = level_perm(apply, "b", n)
        body.append(f'Print("{name} n={n} order ", Size(Group(PermList({p1}),PermList({p2}))), "\\n");')
    path.write_text("\n".join(body) + "\nQUIT;\n")

def main():
    lines = []
    info = []
    for name, apply in (("sibling648", apply_sibling), ("gs3", apply_gs3)):
        L, I = act_lines(name, apply, 6)
        lines += L; info += I
    (OUT / "three_ary_actions.txt").write_text("\n".join(lines) + "\n")
    check_gap("sibling648", apply_sibling, [1,2,3], OUT / "check_sibling.g")
    check_gap("gs3", apply_gs3, [1,2,3], OUT / "check_gs3.g")
    print("wrote", len(lines), "ACT lines")
    for row in info[:6]:
        print(row)

if __name__ == "__main__":
    main()
