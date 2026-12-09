SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
binf := "/tmp/ft_in.txt";; boutf := "/tmp/ft_out.txt";;
WordOf := function(a) local w,i; w:=[]; for i in [1..Length(a)] do if a[i]<>0 then Add(w,i); Add(w,a[i]); fi; od; return w; end;;
AlphaVal := function(c,t) local s,i; s:=Zero(GF(p)); for i in [1..Length(t)] do if IsBound(t[i]) then s:=s+c[i]*t[i][1][1]; fi; od; return s; end;;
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
  return rec(Q:=Q,kQ:=kQ,reps:=reps,Mod:=Mod,cs:=cs,D:=D,idx:=idx,wdata:=wdata);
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
Q0 := Image(IsomorphismPcGroup(SmallGroup(81,12)));;
d0 := Prepare(Q0);; Q1 := BuildExt(d0,270);;
d1 := Prepare(Q1);; Q2 := BuildExt(d1,261);;
data := Prepare(Q2);; D := data.D;;
Print("Q2 order ",Size(Q2)," k ",data.kQ," D ",D,"\n");
t0 := Runtime();; pairs := [];;
for code in [1..p^D-1] do
  nn:=code; coeffs:=[];
  for j in [1..D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  S0:=SOf(data,coeffs);
  extE:=BuildExt(data,code);;
  dataE:=Prepare(extE);; rE:=ScanC(dataE);; S1:=rE[1];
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
