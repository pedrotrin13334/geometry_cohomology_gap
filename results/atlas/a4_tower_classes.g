# a4_tower_classes.g
#
# The class number of the third level of the A4-iterated wreath tower
# without enumerating the group.
#
# G_1 = A4, G_2 = A4 wr A4 (order 248832, 78 classes), G_3 = A4 wr G_2
# (order 12^21, about 4.6e22).  The classes of A wr B are the
# B-conjugacy classes of decorated permutations: a representative sigma
# of a class of B, an A-class on each cycle of sigma, modulo the action
# of the centralizer C_B(sigma) on the cycles.  For A4 there are four
# A-classes, so the number of decoration orbits of a class is the
# Burnside average of 4^(number of cycles of c on the cycle set) over
# the centralizer.  Summing over the classes of B gives the class
# number of A4 wr B.
#
# The script first validates the formula on G_2, where the class number
# 78 is known from the atlas, and then computes k(G_3).

ClassCount := function(A, B)
    local d, total, cl, sigma, cyc, cycSets, C, s, c, img, perm, n;
    d := LargestMovedPoint(B);
    total := 0;
    for cl in ConjugacyClasses(B) do
        sigma := Representative(cl);
        cyc := Cycles(sigma, [1 .. d]);
        cycSets := List(cyc, Set);
        C := Centralizer(B, sigma);
        s := 0;
        for c in Elements(C) do
            img := List(cycSets, x -> OnSets(x, c));
            perm := List([1 .. Length(cycSets)],
                         i -> Position(cycSets, img[i]));
            n := Length(Cycles(PermList(perm),
                               [1 .. Length(cycSets)]));
            s := s + 4 ^ n;
        od;
        total := total + s / Size(C);
    od;
    return total;
end;;

A := AlternatingGroup(4);;
G2 := WreathProduct(A, A);;
Print("G2 order ", Size(G2), "\n");
Print("G2 classes by GAP ", Length(ConjugacyClasses(G2)), "\n");
k2 := ClassCount(A, A);;
Print("formula k2 ", k2, "\n");
k3 := ClassCount(A, G2);;
Print("k3 ", k3, "\n");
Print("G3 order ", 12 ^ 21, "\n");
Print("alpha1 ", Float(Log(Float(4)) / Log(Float(12))), "\n");
Print("alpha2 ", Float(Log(Float(k2)) / Log(Float(Size(G2)))), "\n");
Print("alpha3 ",
      Float(Log(Float(k3)) / Log(Float(12 ^ 21))), "\n");
QUIT;
