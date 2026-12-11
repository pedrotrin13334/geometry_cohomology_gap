# a5_tower.g
#
# The class number of the third level of the A5-iterated wreath tower,
# and of mixed simple-base products over the A5 level-2 group.
#
# For the top group G = A wr A (A5 wr A5, degree 25, order 60^6) the
# class profile is computed by conjugacy classes of the centralizers:
# for a class of G with representative g, the Burnside average over
# C_G(g) of c_A^(number of cycles of c on the cycles of g) is
#
#   (1/|C|) * sum over classes [c] of C of |c^C| * c_A^{n_g(c)}.
#
# This avoids enumerating the centralizer, which can be as large as
# 60^5.  The weighted histogram of n_g(c) over each centralizer is
# stored so the class number of B wr G can be evaluated for any base B.
# The same code on G = A4 wr A4 validates against the known A4 tower
# class number k(G_3) = 3105414.

WeightedProfile := function(G, name, path)
    local cls, prof, cl, g, C, cyc, cycSets, ncyc, hist, clc, c,
          img, perm, n, t0, i;
    cls := ConjugacyClasses(G);
    prof := [];
    t0 := Runtime();
    i := 0;
    for cl in cls do
        i := i + 1;
        g := Representative(cl);
        C := Centralizer(G, g);
        cyc := Cycles(g, [1 .. LargestMovedPoint(G)]);
        cycSets := List(cyc, Set);
        ncyc := Length(cyc);
        hist := 0 * [1 .. ncyc];
        for clc in ConjugacyClasses(C) do
            c := Representative(clc);
            img := List(cycSets, x -> OnSets(x, c));
            perm := List([1 .. ncyc], k -> Position(cycSets, img[k]));
            n := Length(Cycles(PermList(perm), [1 .. ncyc]));
            hist[n] := hist[n] + Size(clc);
        od;
        Add(prof, rec(csize := Size(C), hist := hist));
        AppendTo(path, name, "\t", i, "\t", Size(C), "\t", ncyc, "\t",
                 JoinStringsWithSeparator(List(hist, String), ","), "\t",
                 Runtime() - t0, "\n");
    od;
    return prof;
end;;

ClassFromProfile := function(cA, prof)
    local total, cr, s, n;
    total := 0;
    for cr in prof do
        s := 0;
        for n in [1 .. Length(cr.hist)] do
            s := s + cr.hist[n] * cA ^ n;
        od;
        total := total + s / cr.csize;
    od;
    return total;
end;;

Emit := function(path, line)
    AppendTo(path, line);
    Print(line);
end;;

PROF := "/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/a5_tower_profile.tsv";;
RES := "/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/a5_tower_results.tsv";;

A4 := AlternatingGroup(4);;
A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
P7 := TransitiveGroup(7, 5);;

G4 := WreathProduct(A4, A4);;
Print("profiling A4 wr A4 ...\n");
prof4 := WeightedProfile(G4, "A4wrA4", PROF);;
k4 := ClassFromProfile(4, prof4);;
ord4 := Size(A4) ^ 16 * Size(G4);;
Emit(RES, Concatenation("VALID\tA4_wr_G4\t", String(k4), "\t",
                        String(ord4), "\n"));;

G5 := WreathProduct(A5, A5);;
Print("profiling A5 wr A5 ...\n");
prof5 := WeightedProfile(G5, "A5wrA5", PROF);;

for pair in [[A4, "A4"], [A5, "A5"], [P7, "PSL27"], [A6, "A6"]] do
    AA := pair[1];
    cA := NrConjugacyClasses(AA);
    k := ClassFromProfile(cA, prof5);
    ord := Size(AA) ^ 25 * Size(G5);
    Emit(RES, Concatenation("RESULT\t", pair[2], "_over_A5tower\t",
                            String(cA), "\t", String(ord), "\t",
                            String(k), "\n"));
od;

Emit(RES, "ALLDONE\n");
QUIT;
