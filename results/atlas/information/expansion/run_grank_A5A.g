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
ExportGRank := function(H, T, label, dH, n)
  local N, gensT, gensH, perms, s, t, i, j, img, k;
  N := n*dH; gensT := GeneratorsOfGroup(T); gensH := GeneratorsOfGroup(H); perms := [];
  for s in gensT do
    img := [];
    for i in [1..n] do for j in [1..dH] do Add(img, ((i^s)-1)*dH + j); od; od;
    Add(perms, PermList(img));
  od;
  for t in gensH do
    img := [];
    for i in [1..n] do for j in [1..dH] do
      if i = 1 then Add(img, (i-1)*dH + (j^t)); else Add(img, (i-1)*dH + j); fi;
    od; od;
    Add(perms, PermList(img));
  od;
  for k in [1..Length(perms)] do
    Print("ACT\t",label,"\t",N,"\t1\t",k,"\t",JoinStringsWithSeparator(List(ListPerm(perms[k],N),String),","),"\n");
  od;
end;
H := AlternatingGroup(5);;
dH := LargestMovedPoint(H);;
kH := Length(ConjugacyClasses(H));;
for n in [2..12] do
  T := AlternatingGroup(n);;
  k := WreathClassCount(T, kH);;
  olog := n*Log(Float(Size(H))) + Log(Float(Size(T)));;
  alpha := Log(Float(k))/olog;;
  iota := Log(Float(Size(T)))/olog;;
  label := Concatenation("grank_", "A5A", String(n));;
  Print("CLASS\t",label,"\t",n,"\t",Size(H),"\t",Size(T),"\t",k,"\t",alpha,"\t",iota,"\t",olog,"\n");
  ExportGRank(H, T, label, dH, n);
od;
QUIT;
