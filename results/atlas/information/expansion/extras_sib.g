InducedOnCycles := function(C, sigma, n)
  local cyc, gens, pgs, g, p, i, img, j, r;
  cyc := Cycles(sigma, [1..n]); r := Length(cyc);
  gens := GeneratorsOfGroup(C); pgs := [];
  for g in gens do
    p := [];
    for i in [1..r] do
      img := cyc[i][1]^g;
      j := First([1..r], t -> img in cyc[t]);
      Add(p, j);
    od;
    Add(pgs, PermList(p));
  od;
  if Length(pgs) = 0 then pgs := [()]; fi;
  return Group(pgs);
end;
WreathClassCount := function(H, k)
  local n, cl, total, c, sigma, C, cyc, r, Gcyc, gcl, cnt;
  n := LargestMovedPoint(H); cl := ConjugacyClasses(H); total := 0;
  for c in cl do
    sigma := Representative(c); C := Centralizer(H, sigma);
    cyc := Cycles(sigma, [1..n]); r := Length(cyc);
    Gcyc := InducedOnCycles(C, sigma, n);
    gcl := ConjugacyClasses(Gcyc);
    cnt := Sum(gcl, gc -> Size(gc) * k^(Length(Cycles(Representative(gc), [1..r]))));
    cnt := cnt / Size(Gcyc);
    total := total + cnt;
  od;
  return total;
end;
growing := WreathClassCount(AlternatingGroup(5), 7);;
ord := 360^5 * 60;;
Print("growing_alt_A6_A5\t2\t", ord, "\t", growing, "\t", Log(Float(growing))/Log(Float(ord)), "\n");
Esib := Group(PermList([9, 7, 8, 2, 1, 3, 5, 4, 6]), PermList([6, 4, 5, 2, 1, 3, 8, 7, 9]));;
blocks := [[1,2,3],[4,5,6],[7,8,9]];;
act := function(i, e) return First([1..3], j -> OnSets(blocks[i], e) = blocks[j]); end;;
hom := ActionHomomorphism(Esib, [1..3], act);;
Nsib := Kernel(hom);;
aut := AutomorphismGroup(Nsib);;
imgs := List(GeneratorsOfGroup(E), g -> ConjugatorAutomorphism(Nsib, g));;
homAut := GroupHomomorphismByImages(Esib, aut, GeneratorsOfGroup(Esib), imgs);;
Asib := Image(homAut);;
Iout := Log(Float(Size(Asib))) - Log(Float(Size(Nsib)/Size(Center(Nsib))));;
Print("sibling648\t2\t", Size(E), "\t", Size(N), "\t", Size(Asib), "\t", Iout/Log(2.0), "\t", Iout/Log(Float(Size(E))), "\n");
QUIT;
