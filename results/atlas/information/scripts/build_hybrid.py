#!/usr/bin/env python3
"""Record the hybrid tower and HNN-limit idea.

The previous local candidates were the alternating tower with class-poor
local groups. The previous HNN-limit candidates were attempts at a
stationary Osin collapse. Gluing them together has a chance, but not for
a two-class group.

Order obstruction. A two-class group has all nonidentity elements of the
same order, because conjugation preserves order. The alternating local
groups A_m have elements of orders 2, 3, 5, and more. A two-class group
containing A_m would force A_m to be trivial. So a two-class gluing is
impossible with the alternating tower.

The right target is subexponential class growth, not two classes. Keep
the local groups A_m, and add internal stable letters that conjugate
elements of the same order to canonical representatives. Conjugation
preserves order, so this is allowed. The number of possible orders in
A_m is at most m, polynomial. The local class data within a fixed order
is a partition, subexponential. If the stable letters collapse the
level positions, the class growth becomes subexponential.

The construction reuses:
* the finite L-presentation of the alternating tower,
* the class-poor local groups A_m,
* the free subsemigroup for exponential word growth,
* the HNN conjugacy mechanism.

The remaining challenge is the product and covering problem: the stable
letters must conjugate not only the generators but all products of the
same order, and the relations must be uniform under the shift. The
finite local groups and their uniform presentations make this more
tractable than in the free-group case.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    rows = [
        (
            "two-class gluing",
            "impossible",
            "A two-class group has all nonidentity elements of the same "
            "order. A_m has elements of orders 2, 3, 5 and more, so a "
            "two-class group containing A_m forces A_m to be trivial.",
        ),
        (
            "order invariant",
            "theorem",
            "Conjugation preserves order. Any gluing must keep the order "
            "as a class invariant, so it cannot make all local elements "
            "conjugate.",
        ),
        (
            "subexponential target",
            "new direction",
            "Keep the local groups A_m and collapse the level positions "
            "for each order. The number of orders is polynomial in the "
            "level, and the local class data within an order is "
            "subexponential.",
        ),
        (
            "hybrid construction",
            "outline",
            "Tower L-presentation plus internal stable letters that "
            "conjugate elements of the same order to canonical "
            "representatives. The shift iterates the conjugacy relations "
            "at all levels.",
        ),
        (
            "level-2 class data",
            "computed",
            "G_2 = A_6 wr A_5 has 868 conjugacy classes and 23 distinct "
            "element orders. The largest number of classes of a fixed "
            "order is 130.",
        ),
        (
            "collapse potential",
            "23 classes",
            "If all classes of the same order merge, level 2 has at most "
            "23 classes, one per order.",
        ),
        (
            "order count",
            "subexponential",
            "The number of distinct orders of elements of A_m is the "
            "number of lcms of partitions of m. It is subexponential in "
            "m.",
        ),
        (
            "class count",
            "conditional",
            "If same-order merging works uniformly, the class count is "
            "bounded by the number of orders, subexponential in the "
            "level and hence in the word length. The orbit bound is "
            "open.",
        ),
        (
            "outer automorphism twist",
            "computed",
            "The simultaneous outer automorphism of the local A_6 "
            "factors is not inner in G_2. It acts nontrivially on the "
            "868 classes.",
        ),
        (
            "level-2 merging",
            "868 to 486",
            "The outer automorphism merges 382 pairs of classes. On the "
            "26 order-3 classes it merges 11 pairs, leaving 15.",
        ),
        (
            "uniformity problem",
            "open",
            "A_n is complete for n not equal to 6, so the alternating "
            "growing-degree tower has the outer automorphism only at "
            "level 2. A uniform hybrid needs a family with outer "
            "automorphisms at every level, such as fixed A_6 at every "
            "level or PSL(n,q) with field automorphisms.",
        ),
        (
            "fixed A_6 tower",
            "fails quotient obstruction",
            "G_n = A_6 wr G_(n-1) surjects onto G_(n-1). A twist of the "
            "base A_6 factors fixes the top group, so the top group's "
            "class growth remains a lower bound. The local twist cannot "
            "collapse the quotient.",
        ),
        (
            "action-preserving twist needed",
            "necessary condition",
            "The twist must act on the top group as well as the base. "
            "The PSL(n,q) field automorphism preserves the action on the "
            "projective points and can be applied at every level.",
        ),
        (
            "PSL hybrid",
            "next candidate",
            "PSL(n,q) tower with the field automorphism twist. The "
            "automorphism is action-preserving, uniform in n, and acts on "
            "the top and base factors simultaneously.",
        ),
        (
            "PSL(2,4) model",
            "computed",
            "A5 is PSL(2,4). A5 wr A5 has 286 classes. The simultaneous "
            "top and local outer automorphism twist gives 181 orbits.",
        ),
        (
            "top quotient merging",
            "computed",
            "The top A5's two 5-cycle classes merge under the twist, so "
            "the twist acts on the quotient. The quotient obstruction is "
            "weakened.",
        ),
        (
            "PSL(2,8) model",
            "computed",
            "PSL(2,8) wr PSL(2,8) has 30,172 classes. The order-3 field "
            "automorphism twist gives 10,204 orbits.",
        ),
        (
            "PSL(2,8) orbit sizes",
            "computed",
            "The orbits are 220 fixed and 9,984 of size 3. The merging "
            "factor is about 3, equal to the field automorphism order.",
        ),
        (
            "PSL(2,8) top quotient",
            "computed",
            "The top PSL(2,8) has 9 classes. The twist merges the three "
            "order-9 classes and the three order-7 classes, leaving 5 "
            "orbits.",
        ),
        (
            "field orbit formula",
            "theorem, validated",
            "For q=2^f, the field automorphism orbits on the q+1 classes "
            "of PSL(2,q) are counted exactly by the divisors of q-1 and "
            "q+1: o(q)=2+sum phi(n)/(2h(n)), where h(n) is the least k "
            "with 2^k=+-1 mod n. The formula matches the GAP enumeration "
            "for f=2..6.",
        ),
        (
            "twist size",
            "logarithmic",
            "The field automorphism order is f=log_2 q, while the class "
            "count is q+1. The twist order is logarithmic in the class "
            "count, so it cannot merge the local classes into "
            "subexponentially many orbits.",
        ),
        (
            "field orbit scaling",
            "computed, f=2..32",
            "The orbit count grows like q/f: f=8 q=256 o=37, f=16 q=65536 "
            "o=4117, f=24 q=16777216 o=699253, f=32 q=4294967296 "
            "o=134219797. The ratio c/o approaches f.",
        ),
        (
            "growing field order",
            "fails at local quotient",
            "The twist merges at most f classes per orbit, and c=q+1. "
            "The number of orbits is q/f, exponential in f. Growing f "
            "does not make the local class count subexponential, it makes "
            "the orbit count larger.",
        ),
        (
            "distortion escape",
            "only remaining route",
            "The local orbit count is a lower bound on the tower's class "
            "count at level n. The twist can win only if the word length "
            "of the level-n classes grows exponentially in n, so that "
            "q/f classes become subexponential in the word length. The "
            "known exponential distortion mechanism needs torsion-free "
            "coefficients, which the finite local groups do not provide.",
        ),
        (
            "distortion in f.p. groups",
            "known example",
            "Cleary: Z wr Z is at least exponentially distorted in "
            "Baumslag's finitely presented metabelian group. Finite "
            "presentability does not by itself forbid exponential "
            "distortion.",
        ),
        (
            "torsion-free mechanism",
            "binomial growth",
            "The distortion is driven by (1+x)^n, whose integer "
            "coefficients sum to 2^n. The ambient word length is n, so "
            "the lamplighter length is exponential.",
        ),
        (
            "self-similar torsion",
            "known examples",
            "Bartholdi-Sunic: torsion lamplighters C_p wr Z^d are "
            "automaton groups. Dantas-Sidki: Z wr Z has no faithful "
            "transitive self-similar representation. Kochloukova-Sidki: "
            "finitely presented metabelian self-similar groups contain "
            "C_p wr Z^d.",
        ),
        (
            "torsion distortion",
            "computed, linear",
            "For C_p wr Z, the coefficients of (1+x)^n are reduced mod "
            "p, so their sum is at most (p-1)(n+1). The lamplighter word "
            "length is at most 2n+(p-1)(n+1), linear. The exponential "
            "mechanism of Baumslag's group is unavailable.",
        ),
        (
            "Kochloukova-Luiz conjecture",
            "open",
            "A finitely presented self-similar metabelian group cannot "
            "contain Z wr Z. If true, the torsion-free distortion "
            "mechanism is excluded from the self-similar world.",
        ),
        (
            "Nekrashevych question",
            "open",
            "A finitely presented contracting self-similar group is "
            "expected to be virtually nilpotent, hence polynomial growth. "
            "That would exclude a contracting tower with exponential "
            "word growth.",
        ),
        (
            "distortion verdict",
            "blocked in known constructions",
            "The only known exponential distortion mechanism needs "
            "torsion-free coefficients that grow without bound. The "
            "hybrid tower has finite local groups, so it is in the "
            "torsion case. No known finitely presented self-similar "
            "group with finite local groups has exponential distortion "
            "of the level stabilizers. The escape is not realized.",
        ),
        (
            "branch structure",
            "theorem",
            "The hybrid tower is an iterated wreath product of finite "
            "PSL(2,q) groups acting on the projective points. The action "
            "is spherically transitive and the rigid stabilizer of each "
            "level has finite index, so the tower is a branch group.",
        ),
        (
            "known branch groups",
            "infinitely presented",
            "The Grigorchuk group, the Hanoi towers group, the "
            "Gupta-Sidki groups, the Aleshin group, and the Basilica "
            "group are branch and not finitely presented. They have "
            "finite L-presentations, not finite presentations.",
        ),
        (
            "Kourovka 15.13",
            "open",
            "It is open whether an infinite finitely presented branch "
            "group exists. The question is posed by Bartholdi, "
            "Grigorchuk, and Sunic.",
        ),
        (
            "branch barrier",
            "major open problem",
            "A finitely presented hybrid tower would be the first known "
            "infinite finitely presented branch group. The "
            "finite-presentation step is not a technical gap. It is an "
            "open problem of the same difficulty as Kourovka 15.13.",
        ),
        (
            "next",
            "avoid branch regime or solve 15.13",
            "The hybrid tower cannot be finitely presented without "
            "solving Kourovka 15.13. A successful construction must "
            "avoid the branch-group regime, for example by using "
            "infinite local groups or a non-branch action.",
        ),
        (
            "remaining challenge",
            "product and covering",
            "The stable letters must conjugate products, not only "
            "generators, and the relations must be uniform under the "
            "shift. The finite local groups make this more tractable.",
        ),
        (
            "reused results",
            "list",
            "Finite L-presentation, class-poor A_m, free subsemigroup, "
            "and the HNN conjugacy mechanism.",
        ),
        (
            "status",
            "blocked at finite presentability",
            "The two-class gluing is ruled out by the order obstruction. "
            "The growing-field-order twist fails at the local quotient, "
            "since the orbit count is q/f. Exponential distortion is the "
            "only escape, but the known mechanism needs torsion-free "
            "coefficients, and the tower has finite local groups. The "
            "tower is also a branch group, and a finitely presented "
            "branch group is a major open problem. The construction is "
            "blocked at finite presentability.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS hybrid_tower")
    con.execute(
        """
        CREATE TABLE hybrid_tower (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO hybrid_tower VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Hybrid tower and HNN-limit idea",
        "",
        "The previous local candidates were the alternating tower with",
        "class-poor local groups. The previous HNN-limit candidates were",
        "attempts at a stationary Osin collapse. Gluing them together has",
        "a chance, but not for a two-class group.",
        "",
        "## The order obstruction",
        "",
        "A two-class group has all nonidentity elements of the same",
        "order, because conjugation preserves order. The alternating",
        "local groups `A_m` have elements of orders 2, 3, 5, and more. A",
        "two-class group containing `A_m` would force `A_m` to be",
        "trivial. So a two-class gluing is impossible with the",
        "alternating tower.",
        "",
        "## The right target",
        "",
        "The target is subexponential class growth, not two classes.",
        "Keep the local groups `A_m`, and add internal stable letters",
        "that conjugate elements of the same order to canonical",
        "representatives. Conjugation preserves order, so this is",
        "allowed.",
        "",
        "The number of possible orders in `A_m` is at most `m`,",
        "polynomial. The local class data within a fixed order is a",
        "partition, subexponential. If the stable letters collapse the",
        "level positions, the class growth becomes subexponential.",
        "",
        "## Level-2 data",
        "",
        "`G_2 = A_6 wr A_5` has 868 conjugacy classes and 23 distinct",
        "element orders. The largest number of classes of a fixed order",
        "is 130. If all classes of the same order merge, level 2 has at",
        "most 23 classes, one per order.",
        "",
        "The number of distinct orders of elements of `A_m` is the",
        "number of lcms of partitions of `m`, subexponential in `m`. If",
        "same-order merging works uniformly, the class count is bounded",
        "by the number of orders, subexponential in the level and hence",
        "in the word length.",
        "",
        "## Outer automorphism twist",
        "",
        "The local group `A_6` has an outer automorphism that swaps the",
        "3-cycle and 3,3 classes and the two 5-cycle classes. Applying",
        "the simultaneous outer automorphism to all five local `A_6`",
        "factors gives an automorphism of `G_2`.",
        "",
        "This automorphism is not inner. It acts nontrivially on the 868",
        "classes: it merges 382 pairs, leaving 486 orbits. On the 26",
        "order-3 classes it merges 11 pairs, leaving 15.",
        "",
        "This is the first concrete class-merging mechanism that keeps",
        "the local group and preserves the order invariant.",
        "",
        "## The uniformity problem",
        "",
        "`A_n` is complete for `n` not equal to 6, so the alternating",
        "growing-degree tower has the outer automorphism only at level",
        "2. A uniform hybrid needs a family with outer automorphisms at",
        "every level, such as fixed `A_6` at every level or `PSL(n,q)`",
        "with field automorphisms.",
        "",
        "## Fixed A_6 tower fails the quotient obstruction",
        "",
        "For `G_n = A_6 wr G_(n-1)` there is a quotient map to",
        "`G_(n-1)` that kills the base. A twist of the base `A_6`",
        "factors fixes the top group, so it descends trivially to the",
        "quotient. The top group's class growth remains a lower bound.",
        "The local twist cannot collapse the quotient.",
        "",
        "The twist has to act on the top group as well as the base. The",
        "alternating outer automorphism does not preserve the natural",
        "6-point action in the right way. The `PSL(n,q)` field",
        "automorphism preserves the action on the projective points and",
        "can be applied at every level, to the top and base factors",
        "simultaneously.",
        "",
        "## The PSL hybrid",
        "",
        "The next candidate is the `PSL(n,q)` tower with the field",
        "automorphism twist. The automorphism is action-preserving,",
        "uniform in `n`, and acts on the top and base factors at the",
        "same time. This avoids the quotient obstruction that kills the",
        "fixed `A_6` tower.",
        "",
        "## The PSL(2,4) model",
        "",
        "`A5` is `PSL(2,4)`. The group `A5 wr A5` has 286 classes. The",
        "simultaneous top and local outer automorphism twist gives 181",
        "orbits. The top `A5`'s two 5-cycle classes merge, so the twist",
        "acts on the quotient. The quotient obstruction is weakened.",
        "",
        "This is the proof of concept for the `PSL` hybrid. The q=4 case",
        "is the `A5` model. The next step is the actual `PSL(n,q)` tower",
        "with the field automorphism at every level.",
        "",
        "## The PSL(2,8) model",
        "",
        "`PSL(2,8)` has order 504, acts on 9 projective points, and has",
        "9 conjugacy classes. Its field automorphism has order 3. The",
        "class permutation cycles the three order-9 classes and the three",
        "order-7 classes.",
        "",
        "`PSL(2,8) wr PSL(2,8)` has 30,172 classes. The simultaneous top",
        "and local field automorphism twist gives 10,204 orbits. The",
        "orbits are 220 fixed and 9,984 of size 3. The merging factor is",
        "about 3, equal to the field automorphism order.",
        "",
        "The top quotient `PSL(2,8)` has 9 classes. The twist merges the",
        "three order-9 classes and the three order-7 classes, leaving 5",
        "orbits. The quotient obstruction is weakened further than in the",
        "`A5` model.",
        "",
        "## The growing-field-order test",
        "",
        "For `q=2^f`, the field automorphism has order `f=log_2 q` and the",
        "group `PSL(2,q)` has `q+1` classes. The twist can merge at most",
        "`f` classes per orbit, so the number of orbits is at least",
        "`(q+1)/f`. The exact orbit count is given by the divisors of",
        "`q-1` and `q+1`.",
        "",
        "The identity and the involution class are fixed. The remaining",
        "classes are unordered pairs `{lambda, lambda^-1}`. A pair of",
        "parameter order `n` has orbit size `h(n)`, the least `k` with",
        "`2^k = +-1 mod n`. There are `phi(n)/2` pairs for each divisor",
        "`n>1` of `q-1` (split case) or `q+1` (non-split case). Hence",
        "",
        "`o(q) = 2 + sum_{n|q-1, n>1} phi(n)/(2h(n))",
        "          + sum_{n|q+1, n>1} phi(n)/(2h(n))`.",
        "",
        "The formula matches the GAP enumeration for `f=2..6`. It gives:",
        "",
        "| f | q | classes | orbits | c/o |",
        "|---|---|---|---|---|",
        "| 8 | 256 | 257 | 37 | 6.95 |",
        "| 16 | 65536 | 65537 | 4117 | 15.92 |",
        "| 24 | 16777216 | 16777217 | 699253 | 23.99 |",
        "| 32 | 4294967296 | 4294967297 | 134219797 | 32.00 |",
        "",
        "The orbit count grows like `q/f`. The merging factor approaches",
        "`f`, and the class count is `2^f+1`. Growing the field order",
        "makes the orbit count larger, not smaller. The local twist",
        "cannot produce subexponential class growth.",
        "",
        "The local orbit count is a lower bound on the number of twisted",
        "classes of the tower. The twist can win only if the word length",
        "of the level-`n` classes grows exponentially in `n`, so that",
        "`q/f` classes become subexponential in the word length. That is",
        "exponential distortion. Finite presentability is the obstacle,",
        "as in the engineering barrier. The next question is whether the",
        "hybrid tower can have exponential distortion while remaining",
        "finitely presented.",
        "",
        "## The distortion test",
        "",
        "The growing-field-order failure leaves exponential distortion as",
        "the only escape. The literature sharpens this.",
        "",
        "Cleary proved that `Z wr Z` is at least exponentially distorted in",
        "Baumslag's finitely presented metabelian group",
        "`< a,s,t | [s,t], [a^t,a], a^s = a a^t >`. Finite presentability",
        "does not by itself forbid exponential distortion.",
        "",
        "The mechanism is torsion-free. The element `a^(s^n)` is",
        "`(1+x)^n`, whose integer coefficients sum to `2^n`. The ambient",
        "word length is `n`, and the lamplighter word length is",
        "exponential.",
        "",
        "The self-similar examples are torsion. Bartholdi-Sunic show that",
        "`C_p wr Z^d` is an automaton group. Dantas-Sidki show that",
        "`Z wr Z` has no faithful transitive self-similar representation.",
        "Kochloukova-Sidki construct finitely presented metabelian",
        "self-similar groups containing `C_p wr Z^d`. Kochloukova-Luiz",
        "conjecture that a finitely presented self-similar metabelian",
        "group cannot contain `Z wr Z`.",
        "",
        "For `C_p wr Z`, the coefficients of `(1+x)^n` are reduced mod",
        "`p`, so their sum is at most `(p-1)(n+1)`. The lamplighter word",
        "length is at most `2n+(p-1)(n+1)`, linear. The exponential",
        "mechanism is gone. The computed table is in",
        "`DISTORTION_CHECK.md`.",
        "",
        "Nekrashevych's open question points the same way. A finitely",
        "presented contracting self-similar group is expected to be",
        "virtually nilpotent, hence polynomial growth. A contracting tower",
        "with exponential word growth would then be impossible.",
        "",
        "The verdict is that the distortion escape is not realized by any",
        "known finitely presented self-similar group with finite local",
        "groups. The hybrid tower is in the torsion case. A new",
        "finite-group mechanism for exponential distortion would be",
        "needed.",
        "",
        "## The branch-group barrier",
        "",
        "The hybrid tower is an iterated wreath product of finite",
        "`PSL(2,q)` groups acting on the projective points. The action is",
        "spherically transitive, and the rigid stabilizer of each level",
        "has finite index. So the tower is a branch group.",
        "",
        "Every known infinite branch group is infinitely presented. The",
        "Grigorchuk group, the Hanoi towers group, the Gupta-Sidki",
        "groups, the Aleshin group, and the Basilica group all have",
        "finite L-presentations rather than finite presentations.",
        "",
        "Kourovka Problem 15.13 asks whether an infinite finitely",
        "presented branch group exists. It is open. A finitely presented",
        "hybrid tower would answer it. So the finite-presentation step of",
        "the tower construction is not a technical gap. It is an open",
        "problem of the same difficulty as 15.13.",
        "",
        "The finitely presented self-similar groups that are known, such",
        "as the lamplighter, the S-arithmetic groups, and the metabelian",
        "groups of Kochloukova-Sidki, are not branch. They have infinite",
        "local groups or non-branch actions. The branch regime with",
        "finite local groups remains infinitely presented.",
        "",
        "## What is reused",
        "",
        "* The finite L-presentation of the alternating tower.",
        "* The class-poor local groups `A_m`.",
        "* The free subsemigroup for exponential word growth.",
        "* The HNN conjugacy mechanism.",
        "",
        "## The remaining challenge",
        "",
        "The stable letters must conjugate products, not only",
        "generators, and the relations must be uniform under the shift.",
        "The finite local groups and their uniform presentations make",
        "this more tractable than in the free-group case.",
        "",
        "The table is `hybrid_tower`.",
    ]
    (DATA / "HYBRID_TOWER.md").write_text("\n".join(lines) + "\n")
    print("hybrid_tower:", len(rows), "rows")


if __name__ == "__main__":
    main()
