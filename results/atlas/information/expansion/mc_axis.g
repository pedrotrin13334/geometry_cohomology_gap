SetPrintFormattingStatus("*stdout*", false);;
AxisData := function(G)
  local P, N, k, alpha, gens, kk, Fix, F1, F2, F2p, trL, m2, q, D, C, Aord, Inord, iota;
  P := Image(RegularActionHomomorphism(G)); N := Size(P); k := Length(ConjugacyClasses(P));
  alpha := Log(Float(k))/Log(Float(N));
  gens := GeneratorsOfGroup(P); kk := Length(gens);
  Fix := p -> Number([1..N], i -> i^p = i);
  F1 := Sum(gens, Fix);
  F2 := Sum([1..kk], s -> Sum([1..kk], t -> Fix(gens[s]*gens[t])));
  F2p := Sum([1..kk], s -> Sum([1..kk], t -> Fix(gens[s]*gens[t]^-1)));
  trL := N - F1/kk;
  m2 := (N - F1/kk + (F2+F2p)/(2*kk*kk))/N;
  q := m2 - (trL/N)^2;
  D := DerivedSubgroup(P);
  if Size(D) = 1 then iota := 0.0;
  else
    C := Centralizer(P, GeneratorsOfGroup(D));
    Aord := N/Size(C); Inord := Size(D)/Size(Intersection(D,C));
    iota := Log(Float(Aord/Inord))/Log(2.0)/Log(Float(N));
  fi;
  return [N,k,alpha,q,Size(D),iota];
end;
ORD := @ORDER@;; SAMP := @SAMPLE@;;
for t in [1..SAMP] do
  i := Random([1..NumberSmallGroups(ORD)]);;
  G := SmallGroup(ORD, i);;
  res := CALL_WITH_CATCH(AxisData, [G]);;
  if res[1] then
    r := res[2];;
    Print("MC\t",ORD,"\t",i,"\t",r[1],"\t",r[2],"\t",r[3],"\t",r[4],"\t",r[5],"\t",r[6],"\n");
  else Print("MCFAIL\t",ORD,"\t",i,"\n"); fi;
od;
QUIT;
