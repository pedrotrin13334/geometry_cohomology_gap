# Extension action defects for the Gibbs families.
#
# For each family and level n, build the natural projection
#   G_n -> G_{n-1}
# from the FR generators, compute the kernel N, and the action defects
#   I_alpha = log2 |alpha(Q)|,  I_alpha_out = log2 |alpha(Q) / (alpha(Q) cap Inn(N))|.
#
# Output:
#   EA name n order_n order_n1 kernel Ialpha IalphaOut

LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;

Log2Bits := x -> Log(1.0 * x) / Log(2.0);;

ActionDefects := function(E, N)
    local eltsN, posN, pi, Q, perms, q, r, perm, aimg, inn, i;
    eltsN := Elements(N);
    posN := NewDictionary(eltsN, true);
    for i in [1..Length(eltsN)] do AddDictionary(posN, eltsN[i], i); od;
    pi := NaturalHomomorphismByNormalSubgroup(E, N);
    Q := Image(pi);
    perms := [];
    for q in GeneratorsOfGroup(Q) do
        r := PreImagesRepresentative(pi, q);
        perm := PermList(List(eltsN, n -> LookupDictionary(posN, r * n * r^-1)));
        Add(perms, perm);
    od;
    aimg := Group(perms);
    inn := Group(List(GeneratorsOfGroup(N),
        n -> PermList(List(eltsN, x -> LookupDictionary(posN, n * x * n^-1)))));
    return rec(
        Ialpha := Log2Bits(Size(aimg)),
        IalphaOut := Log2Bits(Size(aimg) / Size(Intersection(aimg, inn)))
    );
end;;

DoFR := function(G, name, nmax)
    local n, en, en1, pn, pn1, gensn, gensn1, pi, N, d;
    for n in [2..nmax] do
        en := EpimorphismPermGroup(G, n);
        en1 := EpimorphismPermGroup(G, n - 1);
        pn := Image(en);
        pn1 := Image(en1);
        gensn := List(GeneratorsOfGroup(G), g -> Image(en, g));
        gensn1 := List(GeneratorsOfGroup(G), g -> Image(en1, g));
        pi := GroupHomomorphismByImagesNC(pn, pn1, gensn, gensn1);
        N := Kernel(pi);
        d := ActionDefects(pn, N);
        Print("EA\t", name, "\t", n, "\t", Size(pn), "\t", Size(pn1), "\t",
              Size(N), "\t", d.Ialpha, "\t", d.IalphaOut, "\n");
    od;
end;;

DoMealy := function(name, trans, outs, nmax)
    local n, gs, gensn, gensn1, pn, pn1, pi, N, d;
    gs := List([1..Length(trans)], i -> MealyElement(trans, outs, i));
    for n in [2..nmax] do
        gensn := List(gs, g -> ActivityPerm(g, n));
        gensn1 := List(gs, g -> ActivityPerm(g, n - 1));
        pn := Group(gensn);
        pn1 := Group(gensn1);
        pi := GroupHomomorphismByImagesNC(pn, pn1, gensn, gensn1);
        N := Kernel(pi);
        d := ActionDefects(pn, N);
        Print("EA\t", name, "\t", n, "\t", Size(pn), "\t", Size(pn1), "\t",
              Size(N), "\t", d.Ialpha, "\t", d.IalphaOut, "\n");
    od;
end;;

DoFR(GrigorchukGroup, "grigorchuk", 5);;
DoFR(BasilicaGroup, "basilica", 5);;
DoFR(HanoiGroup(3), "hanoi3", 5);;
DoFR(GuptaSidkiGroups(3), "gs3", 5);;
DoFR(FabrykowskiGuptaGroups(3), "fg", 5);;

DoMealy("a3_7797be5f77", [[2,2],[3,1],[1,1]], [(1,2),(),(1,2)], 6);;
DoMealy("a4b_742f520864", [[2,2],[4,1],[2,1],[1,1]], [(),(1,2),(),()], 6);;
DoMealy("a4b_896a84ea76", [[3,3],[4,3],[1,1],[1,1]], [(),(),(1,2),()], 5);;
DoMealy("a3_09103e5838", [[2,2],[1,1],[1,1]], [(),(1,2),()], 5);;
DoMealy("a3_49fac96780", [[1,1],[3,1],[1,1]], [(1,2),(),()], 5);;
DoMealy("a3_5cc3f2be66", [[1,1],[1,1],[1,1]], [(1,2),(),()], 5);;

QUIT;
