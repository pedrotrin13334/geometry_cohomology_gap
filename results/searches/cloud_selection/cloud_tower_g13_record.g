LoadPackage("fr");;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
p := 2;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
binf := "/tmp/g13_rec_in.txt";;
boutf := "/tmp/g13_rec_out.txt";;
AddShell := function(spec,c,m) local i;
  for i in [1..Length(spec)] do if spec[i][1]=c then spec[i][2]:=spec[i][2]+m; return; fi; od;
  Add(spec,[c,m]); end;;
SortSpec := function(spec) Sort(spec,function(a,b) return a[1]<b[1]; end); return spec; end;;
SpectrumChild := function(Q,qcls,reps,inS)
  local spec,t,q,sz,c;
  spec:=[[p*Size(Q),p]];
  for t in [1..Length(qcls)] do q:=reps[t];
    if q<>One(Q) then sz:=Size(qcls[t]); c:=Size(Q)/sz;
      if inS[t] then c:=p*c; fi; AddShell(spec,c,p*sz); fi; od;
  return SortSpec(spec); end;;
WordOf := function(a) local w,i; w:=[]; for i in [1..Length(a)] do if a[i]<>0 then Add(w,i); Add(w,a[i]); fi; od; return w; end;;
AlphaVal := function(c,t) local s,i; s:=Zero(GF(p)); for i in [1..Length(t)] do if IsBound(t[i]) then s:=s+c[i]*t[i][1][1]; fi; od; return s; end;;
ParentSpectrum := function(Q,qcls,reps)
  local spec,t,q,sz,c;
  spec:=[[Size(Q),1]];
  for t in [1..Length(qcls)] do q:=reps[t];
    if q<>One(Q) then sz:=Size(qcls[t]); c:=Size(Q)/sz; AddShell(spec,c,sz); fi; od;
  return SortSpec(spec); end;;
Prepare := function(Q)
  local P,qcls,kQ,reps,aexp,cgens,Mod,C,cs,cc,imgs,Bo,D,idx,wdata,t,de,t1,t2,w,j;
  P:=Pcgs(Q); qcls:=ConjugacyClasses(Q); kQ:=Length(qcls); reps:=List(qcls,Representative);
  aexp:=List(reps,q->ExponentsOfPcElement(P,q));
  cgens:=List(reps,q->List(GeneratorsOfGroup(Centralizer(Q,q)),r->ExponentsOfPcElement(P,r)));
  Mod:=GModuleByMats(List(P,x->IdentityMat(1,GF(p))),GF(p)); C:=CollectorSQ(Q,Mod,false);
  cs:=TwoCocycles(Q,Mod); cc:=TwoCohomology(Q,Mod); imgs:=List(cs,x->Image(cc.cohom,x));
  Bo:=Basis(VectorSpace(GF(p),imgs)); D:=Length(Bo); idx:=List(Bo,b->Position(imgs,b));
  wdata:=[];
  for t in [1..kQ] do
    w:=[];
    for de in cgens[t] do
      t1:=CollectedWordSQ(C,WordOf(aexp[t]),WordOf(de)).tail;;
      t2:=CollectedWordSQ(C,WordOf(de),WordOf(aexp[t])).tail;;
      Add(w,List([1..D],j->AlphaVal(cs[idx[j]],t1)-AlphaVal(cs[idx[j]],t2)));
    od;
    Add(wdata,w);
  od;
  return rec(Q:=Q,kQ:=kQ,reps:=reps,qcls:=qcls,sizes:=List(qcls,Size),
             specP:=ParentSpectrum(Q,qcls,reps),
             Mod:=Mod,cs:=cs,D:=D,idx:=idx,wdata:=wdata);
end;;
ScanC := function(data)
  local str,sout,lines,parts,line,bestS,cands,t,w,j;
  str:=Concatenation(String(p)," ",String(data.D)," ",String(data.kQ-1),"\n");
  for t in [1..data.kQ] do if data.reps[t]<>One(data.Q) then
    str:=Concatenation(str,String(Length(data.wdata[t]))," ");
    for w in data.wdata[t] do for j in [1..data.D] do str:=Concatenation(str,String(IntFFE(w[j]))," "); od; od;
    str:=Concatenation(str,"\n");
  fi; od;
  FileString(binf,str); Exec(Concatenation("sh -c '",cbin," ",binf," ",boutf," 0'"));
  sout:=StringFile(boutf); lines:=Filtered(SplitString(sout,"\n"),x->x<>"");
  parts:=Filtered(SplitString(lines[1]," "),x->x<>""); bestS:=Int(parts[2]); cands:=[];
  for line in lines do parts:=Filtered(SplitString(line," "),x->x<>"");
    if Length(parts)>=3 and parts[1]="MIN" and Int(parts[2])=0 then Add(cands,Int(parts[3])); fi; od;
  return [bestS,cands];
end;;
BuildExt := function(data,code)
  local nn,coeffs,c,j;
  nn:=code; coeffs:=[];
  for j in [1..data.D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  c:=0*data.cs[1];
  for j in [1..data.D] do c:=c+(coeffs[j]*One(GF(p)))*data.cs[data.idx[j]]; od;
  return Extension(data.Q,data.Mod,c);
end;;
SOf := function(data,coeffs)
  local S,t,ok,w,val,j;
  S:=0;
  for t in [1..data.kQ] do
    if data.reps[t]<>One(data.Q) then
      ok:=true;
      for w in data.wdata[t] do
        val:=Zero(GF(p));
        for j in [1..data.D] do val:=val+coeffs[j]*w[j]; od;
        if val<>Zero(GF(p)) then ok:=false; break; fi;
      od;
      if ok then S:=S+1; fi;
    fi;
  od;
  return S;
end;;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
G13 := Group(ActivityPerm(g1, 13), ActivityPerm(g2, 13));;
Q := Image(IsomorphismPcGroup(G13));;
Print("== parent G13 ==\n");
Print("order ", Size(Q), " k ", Length(ConjugacyClasses(Q)), "\n");
Print("abelian invariants ", AbelianInvariants(Q), "\n");
Print("derived ", Size(DerivedSubgroup(Q)), " center ", Size(Center(Q)), "\n");
if IsPcGroup(Q) then Print("nilpotency class ", NilpotencyClassOfGroup(Q), "\n"); fi;
Print("spectrum ", ParentSpectrum(Q, ConjugacyClasses(Q), List(ConjugacyClasses(Q),Representative)), "\n");
d := Prepare(Q);;
res := ScanC(d);;
Print("== level 13 scan ==\n");
Print("D ", d.D, " MINS ", res[1], " ncands ", Length(res[2]), "\n");
Print("codes ", res[2], "\n");
code := res[2][1];;
coeffs := [];; nn := code;;
for j in [1..d.D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
Print("chosen code ", code, " coeffs ", coeffs, "\n");
Print("split count SOf ", SOf(d, coeffs), "\n");
split := [];;
for t in [1..d.kQ] do
  if d.reps[t] <> One(d.Q) then
    ok := true;
    for w in d.wdata[t] do
      val := Zero(GF(p));
      for j in [1..d.D] do val := val + coeffs[j]*w[j]; od;
      if val <> Zero(GF(p)) then ok := false; break; fi;
    od;
    if ok then Add(split, [t, Size(d.qcls[t]), Size(d.Q)/Size(d.qcls[t])]); fi;
  fi;
od;
Print("split classes [index, class size, centralizer] ", split, "\n");
ExtG := BuildExt(d, code);;
Print("== built E14 ==\n");
Print("order ", Size(ExtG), " k ", Length(ConjugacyClasses(ExtG)), "\n");
Print("abelian invariants ", AbelianInvariants(ExtG), "\n");
Print("derived ", Size(DerivedSubgroup(ExtG)), " center ", Size(Center(ExtG)), "\n");
if IsPcGroup(ExtG) then Print("nilpotency class ", NilpotencyClassOfGroup(ExtG), "\n"); fi;
Print("spectrum ", ParentSpectrum(ExtG, ConjugacyClasses(ExtG), List(ConjugacyClasses(ExtG),Representative)), "\n");
Q2 := ExtG;;
for step in [2..4] do
  dd := Prepare(Q2);;
  rr := ScanC(dd);;
  Print("== level ", 12+step, " scan ==\n");
  Print("order ", Size(Q2), " k ", Length(ConjugacyClasses(Q2)), " D ", dd.D, " MINS ", rr[1], " ncands ", Length(rr[2]), "\n");
  Print("codes ", rr[2], "\n");
  if Length(rr[2]) = 0 then Print("NO CODES\n"); break; fi;
  cc := rr[2][1];;
  cof := [];; nnn := cc;;
  for j in [1..dd.D] do Add(cof, nnn mod p); nnn := QuoInt(nnn,p); od;
  Print("chosen code ", cc, " coeffs ", cof, "\n");
  Q2 := BuildExt(dd, cc);;
  Print("built order ", Size(Q2), " k ", Length(ConjugacyClasses(Q2)), "\n");
  Print("abelian invariants ", AbelianInvariants(Q2), "\n");
  Print("derived ", Size(DerivedSubgroup(Q2)), " center ", Size(Center(Q2)), "\n");
  Print("spectrum ", ParentSpectrum(Q2, ConjugacyClasses(Q2), List(ConjugacyClasses(Q2),Representative)), "\n");
od;
QUIT;
