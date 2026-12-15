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
end;;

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
end;;

d := 6;; G := AlternatingGroup(d);;
k1 := Length(ConjugacyClasses(G));;
k2 := WreathClassCount(G, k1);;
k3 := WreathClassCount(G, k2);;
t0 := Runtime();;
k4 := WreathClassCount(G, k3);;
t1 := Runtime();;
Print("V6L4CLASS\t", k1, "\t", k2, "\t", k3, "\t", k4, "\t",
      Log(1.0*k3)/Log(2.0), "\t", Log(1.0*k4)/Log(2.0), "\t", t1-t0, "\n");

# Level-4 min realization of V_6(A_6) on 6^4 points.
# Top generators act on the first coordinate.  The recursive generator
# acts on the last coordinate along the all-1 prefix.
ExportMin4 := function(G, label)
  local d, N, gens, perms, s, t, i, j, k, l, img, idx;
  d := LargestMovedPoint(G); N := d^4; gens := GeneratorsOfGroup(G);
  perms := [];
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do for k in [1..d] do for l in [1..d] do
      Add(img, ((i^s)-1)*d^3 + (j-1)*d^2 + (k-1)*d + l);
    od; od; od; od;
    Add(perms, PermList(img));
  od;
  for t in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do for k in [1..d] do for l in [1..d] do
      if i=1 and j=1 and k=1 then
        Add(img, l^t);
      else
        Add(img, (i-1)*d^3 + (j-1)*d^2 + (k-1)*d + l);
      fi;
    od; od; od; od;
    Add(perms, PermList(img));
  od;
  for idx in [1..Length(perms)] do
    Print("ACT\t", label, "\t", N, "\t", 4, "\t", idx, "\t",
          JoinStringsWithSeparator(List(ListPerm(perms[idx], N), String), ","), "\n");
  od;
end;;

ExportMin4(G, "V6_A_L4");
QUIT;
