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
  if Size(D)=1 then iota := 0.0;
  else
    C := Centralizer(P, GeneratorsOfGroup(D));
    Aord := N/Size(C); Inord := Size(D)/Size(Intersection(D,C));
    iota := Log(Float(Aord/Inord))/Log(2.0)/Log(Float(N));
  fi;
  return [P,N,k,alpha,q,Size(D),iota];
end;
for pair in [[CyclicGroup(2),"C2"],[CyclicGroup(3),"C3"],[SymmetricGroup(3),"S3"],[DihedralGroup(8),"D8"],[QuaternionGroup(8),"Q8"]] do
  r := AxisData(pair[1]);
  Print(pair[2]," size ",r[2]," classes ",r[3]," alpha ",r[4]," q ",r[5]," der ",r[6]," iota ",r[7],"\n");
od;
QUIT;
