SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
H2Dim := function(Q) local Mod,cs,cc; Mod:=GModuleByMats(List(Pcgs(Q),x->IdentityMat(1,GF(p))),GF(p)); cs:=TwoCocycles(Q,Mod); cc:=TwoCohomology(Q,Mod); if Length(cs)=0 then return 0; fi; return Dimension(VectorSpace(GF(p),List(cs,c->Image(cc.cohom,c)))); end;;
Analyze := function(Q,label,maxcodes)
  local P,Mod,cs,cc,imgs,Bo,D,idx,hist,code,nn,coeffs,c,ext,dE,rk,h;
  P := Pcgs(Q);
  Mod := GModuleByMats(List(P,x->IdentityMat(1,GF(p))),GF(p));
  cs := TwoCocycles(Q,Mod); cc := TwoCohomology(Q,Mod);
  imgs := List(cs,x->Image(cc.cohom,x));
  Bo := Basis(VectorSpace(GF(p),imgs)); D := Length(Bo);
  idx := List(Bo,b->Position(imgs,b));
  hist := [];
  for code in [1..Minimum(p^D-1,maxcodes)] do
    nn := code; coeffs := [];
    for j in [1..D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
    c := 0*cs[1];
    for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
    ext := Extension(Q,Mod,c);
    dE := H2Dim(ext);
    Add(hist, [dE - D + 1, Length(MinimalGeneratingSet(ext))]);
  od;
  Print(label," order ",Size(Q)," dQ ",Length(MinimalGeneratingSet(Q))," D ",D," corrections (c,rank): ",Collected(hist),"\n");
end;;
Analyze(AbelianGroup([3,3]),"C3xC3",1000);
Analyze(Image(IsomorphismPcGroup(SmallGroup(27,3))),"S27,3",1000);
Analyze(Image(IsomorphismPcGroup(SmallGroup(81,12))),"S81,12",300);
QUIT;
