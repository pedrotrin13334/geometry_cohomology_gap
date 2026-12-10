SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 2;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
binf := "/tmp/cc_in.txt";; boutf := "/tmp/cc_out.txt";;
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
LoadPackage("fr");;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
Q2 := Image(IsomorphismPcGroup(Group(ActivityPerm(g1, 13), ActivityPerm(g2, 13))));;

data := Prepare(Q2);; D := data.D;;
Print("Q2 order ",Size(Q2)," k ",data.kQ," D ",D,"\n");
t0 := Runtime();; pairs := [];;
Print("FORMAT transport-profiles-v1\n");
for code in [1..p^D-1] do
  nn:=code; coeffs:=[];
  for j in [1..D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  inS := []; S0:=0;
  for t in [1..data.kQ] do
    if data.reps[t]=One(Q2) then Add(inS,false);
    else
      ok:=true;
      for w in data.wdata[t] do
        val:=Zero(GF(p));
        for j in [1..D] do val:=val+coeffs[j]*w[j]; od;
        if val<>Zero(GF(p)) then ok:=false; break; fi;
      od;
      Add(inS,ok); if ok then S0:=S0+1; fi;
    fi;
  od;
  M0:=1; C10:=Size(Q2);
  for t in [1..data.kQ] do if inS[t] then
    M0:=M0+data.sizes[t]; C10:=C10+Size(Q2)/data.sizes[t]; fi; od;
  specE:=SpectrumChild(Q2,data.qcls,data.reps,inS);
  extE:=BuildExt(data,code);;
  dataE:=Prepare(extE);; rE:=ScanC(dataE);; S1:=rE[1];
  # transport profile of the optimal second lift
  code2:=rE[2][1]; nn2:=code2; coeffs2:=[];
  for j in [1..dataE.D] do Add(coeffs2,nn2 mod p); nn2:=QuoInt(nn2,p); od;
  inS2:=[]; 
  for t in [1..dataE.kQ] do
    if dataE.reps[t]=One(extE) then Add(inS2,false);
    else
      ok2:=true;
      for w in dataE.wdata[t] do
        val:=Zero(GF(p));
        for j in [1..dataE.D] do val:=val+coeffs2[j]*w[j]; od;
        if val<>Zero(GF(p)) then ok2:=false; break; fi;
      od;
      Add(inS2,ok2);
    fi;
  od;
  M1:=1; C11:=Size(extE);
  for t in [1..dataE.kQ] do if inS2[t] then
    M1:=M1+dataE.sizes[t]; C11:=C11+Size(extE)/dataE.sizes[t]; fi; od;
  specF:=SpectrumChild(extE,dataE.qcls,dataE.reps,inS2);
  Print("ROW ",code," S0 ",S0," M0 ",M0," C10 ",C10,
        " S1 ",S1," CODE2 ",code2," M1 ",M1," C11 ",C11,
        " CLOUD ",specE," CLOUD2 ",specF,"\n");
  Add(pairs,[S0,S1]);
od;
Print("all pairs collected ms ",Runtime()-t0,"\n");
Print("distribution ",Collected(pairs),"\n");
# min S1 by S0
s0vals := Set(List(pairs,x->x[1]));
for s0 in s0vals do
  Print("S0 ",s0," minS1 ",Minimum(List(Filtered(pairs,x->x[1]=s0),x->x[2]))," count ",Length(Filtered(pairs,x->x[1]=s0)),"\n");
od;
QUIT;
