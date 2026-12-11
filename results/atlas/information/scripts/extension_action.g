LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
Log2Bits := x -> Log(1.0 * x) / Log(2.0);;
ActionDefects := function(E, N)
    local eltsN, posN, pi, Q, perms, q, r, perm, aimg, inn, i;
    eltsN := Elements(N);;
    posN := NewDictionary(eltsN, true);;
    for i in [1..Length(eltsN)] do AddDictionary(posN, eltsN[i], i); od;
    pi := NaturalHomomorphismByNormalSubgroup(E, N);;
    Q := Image(pi);;
    perms := [];;
    for q in GeneratorsOfGroup(Q) do
        r := PreImagesRepresentative(pi, q);;
        perm := PermList(List(eltsN, n -> LookupDictionary(posN, r * n * r^-1)));;
        Add(perms, perm);
    od;
    aimg := Group(perms);;
    inn := Group(List(GeneratorsOfGroup(N), n -> PermList(List(eltsN, x -> LookupDictionary(posN, n * x * n^-1)))));;
    return rec(Ialpha := Log2Bits(Size(aimg)), IalphaOut := Log2Bits(Size(aimg) / Size(Intersection(aimg, inn))), aimgSize := Size(aimg), innSize := Size(inn));
end;;
DoGroup := function(G, name, mmax)
    local m, em, en, gm, gn, pcgs, imgs, pi, N, d;
    for m in [2..mmax] do
        em := EpimorphismPcGroup(G, m);; en := EpimorphismPcGroup(G, m-1);;
        gm := Image(em);; gn := Image(en);;
        pcgs := Pcgs(gm);;
        imgs := List(pcgs, x -> Image(en, PreImagesRepresentative(em, x)));;
        pi := GroupHomomorphismByImagesNC(gm, gn, pcgs, imgs);;
        N := Kernel(pi);;
        d := ActionDefects(gm, N);;
        Print("EXTACT\t", name, "\t", m, "\t", Size(gm), "\t", Size(gn), "\t", Size(N), "\t", d.Ialpha, "\t", d.IalphaOut, "\n");
    od;
end;;
DoGroup(GrigorchukGroup, "grigorchuk", 5);;
DoGroup(BasilicaGroup, "basilica", 5);;
QUIT;
