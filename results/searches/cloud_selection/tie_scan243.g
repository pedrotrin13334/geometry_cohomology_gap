SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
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
# Exhaustive two-level trade-off over all groups of order 81 with D <= 7.
# For each group and each nonzero cocycle, record the first split count,
# the optimal second split count, the transport budgets and both clouds.
for id in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60] do
  Q := Image(IsomorphismPcGroup(SmallGroup(243,id)));;
  data := Prepare(Q);; D := data.D;;
  Print("GROUP 243 ",id," k ",data.kQ," D ",D,"\n");
  pairs := [];;
  for code in [1..p^D-1] do
    nn:=code; coeffs:=[];
    for j in [1..D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
    inS:=[]; S0:=0;
    for t in [1..data.kQ] do
      if data.reps[t]=One(Q) then Add(inS,false);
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
    M0:=1; C10:=Size(Q);
    for t in [1..data.kQ] do if inS[t] then
      M0:=M0+data.sizes[t]; C10:=C10+Size(Q)/data.sizes[t]; fi; od;
    specE:=SpectrumChild(Q,data.qcls,data.reps,inS);
    extE:=BuildExt(data,code);;
    dataE:=Prepare(extE);; rE:=ScanC(dataE);; S1:=rE[1];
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
    Add(pairs,[S0,S1]);
    Print("ROW ",id," ",code," S0 ",S0," M0 ",M0," C10 ",C10,
          " S1 ",S1," CODE2 ",code2," M1 ",M1," C11 ",C11,
          " CLOUD ",specE," CLOUD2 ",specF,"\n");
  od;
  Print("DIST ",id," ",Collected(pairs),"\n");
  s0vals := Set(List(pairs,x->x[1]));
  for s0 in s0vals do
    Print("STRAT ",id," S0 ",s0," minS1 ",
          Minimum(List(Filtered(pairs,x->x[1]=s0),x->x[2])),
          " count ",Length(Filtered(pairs,x->x[1]=s0)),"\n");
  od;
od;
QUIT;
