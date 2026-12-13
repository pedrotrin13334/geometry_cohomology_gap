SetPrintFormattingStatus("*stdout*", false);;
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
ExportWreath := function(H, label, d)
  local N, gens, perms, s, t, i, j, img, k;
  N := d*d; gens := GeneratorsOfGroup(H); perms := [];
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do Add(img, ((i^s)-1)*d + j); od; od;
    Add(perms, PermList(img));
  od;
  for t in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do
      if i = 1 then Add(img, (i-1)*d + (j^t)); else Add(img, (i-1)*d + j); fi;
    od; od;
    Add(perms, PermList(img));
  od;
  for k in [1..Length(perms)] do
    Print("ACT\t",label,"\t",d,"\t2\t",k,"\t",JoinStringsWithSeparator(List(ListPerm(perms[k],N),String),","),"\n");
  od;
end;
DEG := @DEG@;;
for i in [1..NrTransitiveGroups(DEG)] do
  H := TransitiveGroup(DEG, i);;
  k1 := Length(ConjugacyClasses(H));;
  k2 := WreathClassCount(H, k1);;
  k3 := WreathClassCount(H, k2);;
  a2 := Log(Float(k2))/((DEG+1)*Log(Float(Size(H))));;
  a3 := Log(Float(k3))/((1+DEG+DEG*DEG)*Log(Float(Size(H))));;
  ainf := ((DEG*DEG-1)*a2-1)/(DEG*DEG);;
  label := Concatenation("V",String(DEG),"_T",String(i));;
  Print("CLASS\t",label,"\t",DEG,"\t",i,"\t",Size(H),"\t",k1,"\t",k2,"\t",k3,"\t",a2,"\t",a3,"\t",ainf,"\n");
  ExportWreath(H, label, DEG);
od;
QUIT;
