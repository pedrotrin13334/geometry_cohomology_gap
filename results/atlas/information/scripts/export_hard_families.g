# Export level actions for the harder families.
#
# 1. Iterated alternating wreath towers A_d wr (A_d wr (...)) for d = 4,5,6,7.
# 2. Growing-rank family A5 wr S_n for n = 2..20.
# 3. The Aleshin automaton, a 3-state binary automaton generating F_3.
#
# Output lines:
#   ACT  name  degree  n  generator_index  image_list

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

ExportWreath := function(A, name, degree, nmax)
    local W, n, gens, i, images;
    W := A;
    for n in [1..nmax] do
        gens := GeneratorsOfGroup(W);
        for i in [1..Length(gens)] do
            images := ListPerm(gens[i], DegreeAction(W));
            Print("ACT\t", name, "\t", degree, "\t", n, "\t", i, "\t",
                  JoinL(List(images, String), ","), "\n");
        od;
        W := WreathProduct(A, W);
    od;
end;;

ExportGrowingRank := function(A, degree, nmax)
    local n, W, gens, i, images;
    for n in [2..nmax] do
        W := WreathProduct(A, SymmetricGroup(n));
        gens := GeneratorsOfGroup(W);
        for i in [1..Length(gens)] do
            images := ListPerm(gens[i], DegreeAction(W));
            Print("ACT\tgrowing_rank_A5\t", degree, "\t", n, "\t", i, "\t",
                  JoinL(List(images, String), ","), "\n");
        od;
    od;
end;;

ExportMealy := function(name, trans, outs, degree, nmax)
    local n, s, gs, i, images;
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

ExportWreath(AlternatingGroup(4), "A4_tower", 4, 4);;
ExportWreath(AlternatingGroup(5), "A5_tower", 5, 4);;
ExportWreath(AlternatingGroup(6), "A6_tower", 6, 3);;
ExportWreath(AlternatingGroup(7), "A7_tower", 7, 3);;

ExportGrowingRank(AlternatingGroup(5), 5, 20);;

ExportMealy("aleshin", [[3,2],[2,3],[1,1]], [(1,2),(1,2),()], 2, 10);;

QUIT;
