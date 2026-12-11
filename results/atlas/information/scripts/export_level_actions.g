# Export level actions as explicit generator permutations.
#
# Output lines:
#   ACT  name  degree  n  generator_index  image_list
#
# The image list is the permutation in one-line notation on 1..degree^n.

LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;

JoinL := function(l, sep)
    local s, i;
    s := "";
    for i in [1..Length(l)] do
        if i > 1 then s := Concatenation(s, sep); fi;
        s := Concatenation(s, l[i]);
    od;
    return s;
end;;

ExportFR := function(G, name, degree, nmax)
    local n, e, gens, i, perm, images;
    gens := GeneratorsOfGroup(G);
    for n in [1..nmax] do
        e := EpimorphismPermGroup(G, n);
        for i in [1..Length(gens)] do
            perm := Image(e, gens[i]);
            images := ListPerm(perm, degree^n);
            Print("ACT\t", name, "\t", degree, "\t", n, "\t", i, "\t",
                  JoinL(List(images, String), ","), "\n");
        od;
    od;
end;;

ExportMealy := function(name, trans, outs, degree, nmax)
    local n, s, gs, i, perm, images;
    for n in [1..nmax] do
        gs := List([1..Length(trans)],
                   i -> ActivityPerm(MealyElement(trans, outs, i), n));
        for i in [1..Length(gs)] do
            images := ListPerm(gs[i], degree^n);
            Print("ACT\t", name, "\t", degree, "\t", n, "\t", i, "\t",
                  JoinL(List(images, String), ","), "\n");
        od;
    od;
end;;

ExportFR(GrigorchukGroup, "grigorchuk", 2, 10);;
ExportFR(BasilicaGroup, "basilica", 2, 10);;
ExportFR(HanoiGroup(3), "hanoi3", 3, 6);;
ExportFR(GuptaSidkiGroups(3), "gs3", 3, 6);;
ExportFR(FabrykowskiGuptaGroups(3), "fg", 3, 6);;

ExportMealy("a3_7797be5f77",
            [[2,2],[3,1],[1,1]],
            [(1,2),(),(1,2)], 2, 10);;
ExportMealy("a4b_742f520864",
            [[2,2],[4,1],[2,1],[1,1]],
            [(),(1,2),(),()], 2, 10);;
ExportMealy("a3_5cc3f2be66",
            [[1,1],[1,1],[1,1]],
            [(1,2),(),()], 2, 8);;
ExportMealy("a3_09103e5838",
            [[2,2],[1,1],[1,1]],
            [(),(1,2),()], 2, 8);;
ExportMealy("a3_49fac96780",
            [[1,1],[3,1],[1,1]],
            [(1,2),(),()], 2, 8);;
ExportMealy("a4b_896a84ea76",
            [[3,3],[4,3],[1,1],[1,1]],
            [(),(),(1,2),()], 2, 8);;

QUIT;
