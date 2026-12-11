# Canonical Fisher-colored orbital complex data.
#
# For each group and level, print the orbital count, the Betti number, and
# for each orbital its size, color set (centralizer sizes of transporters),
# and ordered pair list.  The pair list is compressed as u,v;u,v;...

LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
SetPrintFormattingStatus("*stdout*", false);;

JoinPairs := function(pairs)
    local l, i;
    l := [];
    for i in [1..Length(pairs)] do
        Add(l, Concatenation(String(pairs[i][1]), ",", String(pairs[i][2])));
    od;
    return JoinSep(l, ";");
end;;

JoinSep := function(l, sep)
    local s, i;
    s := "";
    for i in [1..Length(l)] do
        if i > 1 then s := Concatenation(s, sep); fi;
        s := Concatenation(s, l[i]);
    od;
    return s;
end;;

DoOne := function(G, name, nmax)
    local n, p, XX, r, i;
    for n in [2..nmax] do
        p := Image(EpimorphismPermGroup(G, n));
        XX := [1..DegreeAction(p)];
        r := OrbitalComplex(p, XX);
        Print("CGH\t", name, "\t", n, "\t", Size(p), "\t", Length(XX), "\t",
              Length(r.orbitals), "\t", r.b1, "\n");
        for i in [1..Length(r.orbitals)] do
            Print("CGO\t", name, "\t", n, "\t", i, "\t",
                  r.orbitals[i].size, "\t", r.orbitals[i].colors, "\t",
                  JoinPairs(r.orbitals[i].orbital), "\n");
        od;
    od;
end;;

DoOne(GrigorchukGroup, "grigorchuk", 4);;
DoOne(BasilicaGroup, "basilica", 4);;
DoOne(HanoiGroup(3), "hanoi3", 2);;
DoOne(GuptaSidkiGroups(3), "gs3", 3);;
DoOne(FabrykowskiGuptaGroups(3), "fg", 3);;

QUIT;
