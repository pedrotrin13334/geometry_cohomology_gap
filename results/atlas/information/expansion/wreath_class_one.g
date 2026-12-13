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

name := GetEnv("GAP_NAME");;
if Length(name) <= 3 and name[1] = 'A' then
  d := Int(name{[2..Length(name)]});; G := AlternatingGroup(d);;
elif Length(name) <= 3 and name[1] = 'S' then
  d := Int(name{[2..Length(name)]});; G := SymmetricGroup(d);;
elif name = "D8reg" then
  G := Image(RegularActionHomomorphism(DihedralGroup(8)));; d := 8;;
elif name = "Q8reg" then
  G := Image(RegularActionHomomorphism(QuaternionGroup(8)));; d := 8;;
elif name = "S3reg" then
  G := Image(RegularActionHomomorphism(SymmetricGroup(3)));; d := 6;;
elif name = "V4reg" then
  G := Image(RegularActionHomomorphism(ElementaryAbelianGroup(4)));; d := 4;;
elif name = "C4reg" then
  G := Image(RegularActionHomomorphism(CyclicGroup(4)));; d := 4;;
else
  Print("unknown name\n"); QUIT;
fi;

k1 := Length(ConjugacyClasses(G));;
t0 := Runtime();;
k2 := WreathClassCount(G, k1);;
t1 := Runtime();;
k3 := WreathClassCount(G, k2);;
t2 := Runtime();;
a2 := Log(Float(k2)) / ((d+1) * Log(Float(Size(G))));;
a3 := Log(Float(k3)) / ((1+d+d*d) * Log(Float(Size(G))));;
ainf := ((d*d-1)*a2 - 1)/(d*d);;
Print(name,"\t",d,"\t",Size(G),"\t",k1,"\t",k2,"\t",k3,"\t",a2,"\t",a3,"\t",ainf,"\t",t1-t0,"\t",t2-t1,"\n");
QUIT;
