SetPrintFormattingStatus("*stdout*", false);;
AxisPerm := function(P, label)
  local N, k, alpha, gens, kk, Fix, F1, F2, F2p, trL, m2, q, D, C, Aord, Inord, iota;
  N := LargestMovedPoint(P); k := Length(ConjugacyClasses(P));
  alpha := Log(Float(k))/Log(Float(N));
  gens := GeneratorsOfGroup(P); kk := Length(gens);
  if kk = 0 then return; fi;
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
  Print("NAMED\t",label,"\t",N,"\t",k,"\t",alpha,"\t",q,"\t",Size(D),"\t",iota,"\n");
end;
TestNamed := function()
  local m, H, F, e12, e23, e13;
  AxisPerm(SymmetricGroup(3), "S3");;
  AxisPerm(AlternatingGroup(5), "A5");;
  AxisPerm(Image(RegularActionHomomorphism(DihedralGroup(10))), "I2_5");;
  H := WreathProduct(Group((1,2)), Group((1,2)));; AxisPerm(H, "lamp_2");;
  F := GF(2);; e12 := IdentityMat(3,F);; e12[1][2] := One(F);;
  e23 := IdentityMat(3,F);; e23[2][3] := One(F);;
  e13 := IdentityMat(3,F);; e13[1][3] := One(F);;
  H := Group([e12,e23,e13]);; AxisPerm(Image(RegularActionHomomorphism(H)), "Heis_2");;
  AxisPerm(PSL(2,5), "PSL25");;
  AxisPerm(MathieuGroup(11), "M11");;
end;
TestNamed();
QUIT;
