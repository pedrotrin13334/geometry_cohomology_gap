# structural_profile.g
#
# Hybrid centralizer profile for G = A wr A.
#
# For a class of G with representative g, the Burnside average over
# C_G(g) of c_A^(number of cycles on the cycles of g) depends only on
# the image H of C_G(g) acting on the cycle set.  When |H| is small,
# enumerate H and average directly.  When |H| is large, fall back to
# the conjugacy classes of the centralizer.  The identity class is the
# main large fallback, and its class list is the class list of G.
#
# Output lines:
#   IMG name i hsize ncyc hist ...
#   CLS name i csize ncyc hist ...
#   DONE name nclasses
#
# The weighted histogram for CLS uses the class sizes of C; the IMG
# histogram is unweighted over the image.

THRESH := 200000;;

Profile := function(A, name, path)
    local G, cls, cl, g, C, cyc, cycSets, ncyc, H, hsize, hist, h, n,
          clc, c, img, perm, i, t0;
    G := WreathProduct(A, A);
    cls := ConjugacyClasses(G);
    t0 := Runtime();
    i := 0;
    for cl in cls do
        i := i + 1;
        g := Representative(cl);
        C := Centralizer(G, g);
        cyc := Cycles(g, [1 .. LargestMovedPoint(G)]);
        cycSets := List(cyc, Set);
        ncyc := Length(cyc);
        H := Action(C, cycSets, OnSets);
        hsize := Size(H);
        if hsize <= THRESH then
            hist := 0 * [1 .. ncyc];
            for h in Elements(H) do
                n := Length(Cycles(h, [1 .. ncyc]));
                hist[n] := hist[n] + 1;
            od;
            AppendTo(path, "IMG\t", name, "\t", String(i), "\t",
                     String(hsize), "\t", String(ncyc), "\t",
                     JoinStringsWithSeparator(List(hist, String), ","),
                     "\t", String(Runtime() - t0), "\n");
        else
            hist := 0 * [1 .. ncyc];
            for clc in ConjugacyClasses(C) do
                c := Representative(clc);
                img := List(cycSets, x -> OnSets(x, c));
                perm := List([1 .. ncyc],
                             k -> Position(cycSets, img[k]));
                n := Length(Cycles(PermList(perm), [1 .. ncyc]));
                hist[n] := hist[n] + Size(clc);
            od;
            AppendTo(path, "CLS\t", name, "\t", String(i), "\t",
                     String(Size(C)), "\t", String(ncyc), "\t",
                     JoinStringsWithSeparator(List(hist, String), ","),
                     "\t", String(Runtime() - t0), "\n");
        fi;
    od;
    AppendTo(path, "DONE\t", name, "\t", String(Length(cls)), "\n");
end;;

P4 := "/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/structural_a4.tsv";;
P5 := "/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/structural_a5.tsv";;
if IsExistingFile(P4) then RemoveFile(P4); fi;
if IsExistingFile(P5) then RemoveFile(P5); fi;
A4 := AlternatingGroup(4);;
A5 := AlternatingGroup(5);;
Print("A4 ...\n");
Profile(A4, "A4wrA4", P4);
Print("A5 ...\n");
Profile(A5, "A5wrA5", P5);
Print("ALLDONE\n");
QUIT;
