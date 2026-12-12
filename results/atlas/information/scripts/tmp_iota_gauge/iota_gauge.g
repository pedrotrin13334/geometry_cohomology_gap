
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
Log2Bits := x -> Log(1.0*x)/Log(2.0);;
IotaConjPerm := function(eltsN, posN, r)
  return PermList(List(eltsN,
    n -> LookupDictionary(posN, r*n*r^-1)));
end;;
Defect := function(eltsN, posN, inn, reps)
  local perms, aimg;
  perms := List(reps, r -> IotaConjPerm(eltsN, posN, r));
  aimg := Group(perms);
  return rec(
    Ialpha := Log2Bits(Size(aimg)),
    IalphaOut := Log2Bits(Size(aimg)/Size(Intersection(aimg, inn))));
end;;
RunIota := function(name, P, N, Q, pi, atlas)
  local eltsN, posN, inn, qelts, sets, pair, gensQ, reps, variants,
        reps2, i, li, ngens, n, d, si, vi, label, total;
  total := Log2Bits(Size(P));
  eltsN := Elements(N);;
  posN := NewDictionary(eltsN, true);;
  for i in [1..Length(eltsN)] do
    AddDictionary(posN, eltsN[i], i);
  od;
  inn := Group(List(GeneratorsOfGroup(N),
    n -> IotaConjPerm(eltsN, posN, n)));;
  qelts := Elements(Q);;
  sets := [GeneratorsOfGroup(Q)];;
  for pair in Combinations(Filtered(qelts, q -> q <> One(Q)), 2) do
    if Size(Group(pair)) = Size(Q) then Add(sets, pair); fi;
  od;
  if Length(sets) > 6 then sets := sets{[1..6]}; fi;
  ngens := GeneratorsOfGroup(N);;
  for si in [1..Length(sets)] do
    gensQ := sets[si];
    reps := List(gensQ, q -> PreImagesRepresentative(pi, q));
    variants := [["base", reps]];
    for i in [1..Length(gensQ)] do
      for li in [1..3] do
        if li = 1 then
          n := One(N);
        elif li = 2 then
          n := ngens[1];
        else
          if Length(ngens) >= 2 then n := ngens[2]; else n := ngens[1]; fi;
        fi;
        reps2 := ShallowCopy(reps);
        reps2[i] := reps2[i] * n;
        Add(variants, [Concatenation("g", String(i), "l", String(li)),
                       reps2]);
      od;
    od;
    for vi in [1..Length(variants)] do
      label := variants[vi][1];
      reps2 := variants[vi][2];
      d := Defect(eltsN, posN, inn, reps2);
      Print("IOTA\t", name, "\t", si, "\t", label, "\t",
            d.Ialpha, "\t", d.IalphaOut, "\t",
            d.IalphaOut/total, "\t", atlas, "\n");
    od;
  od;
end;;

trans := [[4, 4, 1], [4, 4, 4], [1, 3, 1], [1, 2, 2]];; outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
gens2 := List(gs, g -> ActivityPerm(g,2));;
gens1 := List(gs, g -> ActivityPerm(g,1));;
P := Group(gens2);; P1 := Group(gens1);;
pi := GroupHomomorphismByImagesNC(P,P1,gens2,gens1);;
N := Kernel(pi);; Q := Image(pi);;
RunIota("auto_002498", P, N, Q, pi, 0.9032867982);
trans := [[1, 2, 2], [1, 2, 2]];; outs := [PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
gens2 := List(gs, g -> ActivityPerm(g,2));;
gens1 := List(gs, g -> ActivityPerm(g,1));;
P := Group(gens2);; P1 := Group(gens1);;
pi := GroupHomomorphismByImagesNC(P,P1,gens2,gens1);;
N := Kernel(pi);; Q := Image(pi);;
RunIota("auto_011953", P, N, Q, pi, 1.0);
QUIT;
