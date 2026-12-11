# p-local wreath experiment.
#
# Compare the class exponent of
#   UT_3(F_p) wr Q_n,   Sylow_p(A5) wr Q_n,   UT_3(F_p) wr S_n,   A5 wr S_n,
# where Q_n is a Sylow p-subgroup of S_n.
#
# The class number is computed by the Burnside profile formula
#   k(A wr B) = sum_{[b] in Cl(B)} (1/|C_B(b)|)
#               sum_{[c] in Cl(C_B(b))} |c^C| k(A)^{n_b(c)},
# with n_b(c) the number of cycles of c on the cycles of b.

SizeScreen([4096, 1000]);;

WreathClassCount := function(kA, B, n)
    local total, cl, g, C, cyc, cycSets, ncyc, s, clc, c, img, perm, m;
    total := 0;
    for cl in ConjugacyClasses(B) do
        g := Representative(cl);
        C := Centralizer(B, g);
        cyc := Cycles(g, [1..n]);
        cycSets := List(cyc, Set);
        ncyc := Length(cyc);
        s := 0;
        for clc in ConjugacyClasses(C) do
            c := Representative(clc);
            img := List(cycSets, x -> OnSets(x, c));
            perm := List([1..ncyc], i -> Position(cycSets, img[i]));
            m := Length(Cycles(PermList(perm), [1..ncyc]));
            s := s + Size(clc) * kA^m;
        od;
        total := total + s / Size(C);
    od;
    return total;
end;;

RunVariant := function(p, variant, kA, orderA, B, n)
    local k, order, alpha, t0;
    t0 := Runtime();
    k := WreathClassCount(kA, B, n);
    order := orderA^n * Size(B);
    alpha := Log(1.0 * k) / Log(1.0 * order);
    Print("PLOCAL\t", p, "\t", variant, "\t", n, "\t", kA, "\t",
          Length(ConjugacyClasses(B)), "\t", k, "\t", order, "\t",
          alpha, "\t", Runtime() - t0, "\n");
end;;

for p in [2, 3, 5] do
    A5 := AlternatingGroup(5);;
    P := SylowSubgroup(A5, p);;
    kP := Length(ConjugacyClasses(P));;
    GL3 := GL(3, p);;
    U := SylowSubgroup(GL3, p);;
    kU := Length(ConjugacyClasses(U));;
    Print("PLOCAL_GROUP\t", p, "\t", Size(P), "\t", kP, "\t",
          Size(U), "\t", kU, "\n");
    for n in [2..12] do
        Q := SylowSubgroup(SymmetricGroup(n), p);;
        S := SymmetricGroup(n);;
        RunVariant(p, "UT3_Q", kU, Size(U), Q, n);
        RunVariant(p, "SylowA5_Q", kP, Size(P), Q, n);
        RunVariant(p, "UT3_S", kU, Size(U), S, n);
        RunVariant(p, "A5_S", 5, 60, S, n);
    od;
od;;
QUIT;
