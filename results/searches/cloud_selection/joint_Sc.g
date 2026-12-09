SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
WordOf := function(a) local w,i; w:=[]; for i in [1..Length(a)] do if a[i]<>0 then Add(w,i); Add(w,a[i]); fi; od; return w; end;;
AlphaVal := function(c,t) local s,i; s:=Zero(GF(p)); for i in [1..Length(t)] do if IsBound(t[i]) then s:=s+c[i]*t[i][1][1]; fi; od; return s; end;;
H2Dim := function(Q) local Mod,cs,cc; Mod:=GModuleByMats(List(Pcgs(Q),x->IdentityMat(1,GF(p))),GF(p)); cs:=TwoCocycles(Q,Mod); cc:=TwoCohomology(Q,Mod); if Length(cs)=0 then return 0; fi; return Dimension(VectorSpace(GF(p),List(cs,c->Image(cc.cohom,c)))); end;;
Run := function(Q,label,nsample)
  local P,qcls,reps,aexp,cgens,Mod,C,cs,cc,imgs,Bo,D,idx,wdata,SOf,seed,nextrand,trial,coeffs,S,c,ext,cvals;
  P := Pcgs(Q);
  qcls := ConjugacyClasses(Q); reps := List(qcls,Representative);
  aexp := List(reps,q->ExponentsOfPcElement(P,q));
  cgens := List(reps,q->List(GeneratorsOfGroup(Centralizer(Q,q)),r->ExponentsOfPcElement(P,r)));
  Mod := GModuleByMats(List(P,x->IdentityMat(1,GF(p))),GF(p));
  cs := TwoCocycles(Q,Mod); cc := TwoCohomology(Q,Mod);
  imgs := List(cs,x->Image(cc.cohom,x));
  Bo := Basis(VectorSpace(GF(p),imgs)); D := Length(Bo);
  idx := List(Bo,b->Position(imgs,b));
  C := CollectorSQ(Q,Mod,false);
  wdata := [];
  for t in [1..Length(qcls)] do
    w := [];
    for de in cgens[t] do
      t1 := CollectedWordSQ(C,WordOf(aexp[t]),WordOf(de)).tail;;
      t2 := CollectedWordSQ(C,WordOf(de),WordOf(aexp[t])).tail;;
      Add(w,List([1..D],j->AlphaVal(cs[idx[j]],t1)-AlphaVal(cs[idx[j]],t2)));
    od;
    Add(wdata,w);
  od;
  SOf := function(coeffs)
    local S,t,ok,w,val,j;
    S := 0;
    for t in [1..Length(qcls)] do
      if reps[t]<>One(Q) then
        ok := true;
        for w in wdata[t] do
          val := Zero(GF(p));
          for j in [1..D] do val := val + coeffs[j]*w[j]; od;
          if val<>Zero(GF(p)) then ok := false; break; fi;
        od;
        if ok then S := S + 1; fi;
      fi;
    od;
    return S;
  end;;
  seed := 24681357;;
  nextrand := function() seed := (1103515245*seed+12345) mod 2147483648; return seed; end;;
  cvals := [];
  for trial in [1..nsample] do
    coeffs := List([1..D],j->nextrand() mod p);
    if ForAll(coeffs,x->x=0) then coeffs[1]:=1; fi;
    S := SOf(coeffs);
    c := 0*cs[1];
    for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
    ext := Extension(Q,Mod,c);
    Add(cvals,[S,H2Dim(ext)-D+1]);
  od;
  Print(label," D ",D," joint (S,corr): ",Collected(cvals),"\n");
end;;
Run(Image(IsomorphismPcGroup(SmallGroup(81,12))),"S81,12",400);
Run(Image(IsomorphismPcGroup(SmallGroup(27,3))),"S27,3",80);
QUIT;
