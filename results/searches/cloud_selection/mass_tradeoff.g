# Geometric analysis of the two-level split trade-off.
# For representatives of the S0 strata at the order-729 critical group,
# compute the moved mass, the Fisher-Rao distances of the lift and of
# the next lift, and the two-level mass sum.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
binf := "/tmp/mt_in.txt";; boutf := "/tmp/mt_out.txt";;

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
ParentSpectrum := function(Q,qcls,reps)
  local spec,t,q,sz,c;
  spec:=[[Size(Q),1]];
  for t in [1..Length(qcls)] do q:=reps[t];
    if q<>One(Q) then sz:=Size(qcls[t]); c:=Size(Q)/sz; AddShell(spec,c,sz); fi; od;
  return SortSpec(spec); end;;
BCof := function(specP,nP,specC,nC)
  local i,j,bc; bc:=0.0;
  for i in [1..Length(specP)] do for j in [1..Length(specC)] do
    if specP[i][1]=specC[j][1] then bc:=bc+Sqrt(Float(specP[i][2]/nP)*Float(specC[j][2]/nC)); fi; od; od;
  return bc; end;;
FR := function(bc) if bc>=1.0 then return 0.0; fi; return 2.0*Acos(bc); end;;
WordOf := function(a) local w,i; w:=[]; for i in [1..Length(a)] do if a[i]<>0 then Add(w,i); Add(w,a[i]); fi; od; return w; end;;
AlphaVal := function(c,t) local s,i; s:=Zero(GF(p)); for i in [1..Length(t)] do if IsBound(t[i]) then s:=s+c[i]*t[i][1][1]; fi; od; return s; end;;
Prepare := function(Q)
  local P,qcls,kQ,reps,sizes,aexp,cgens,Mod,C,cs,cc,imgs,Bo,D,idx,wdata,t,de,t1,t2,w,j,specP;
  P:=Pcgs(Q); qcls:=ConjugacyClasses(Q); kQ:=Length(qcls); reps:=List(qcls,Representative);
  sizes:=List(qcls,Size); specP:=ParentSpectrum(Q,qcls,reps);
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
  return rec(Q:=Q,qcls:=qcls,kQ:=kQ,reps:=reps,sizes:=sizes,Mod:=Mod,cs:=cs,D:=D,idx:=idx,wdata:=wdata,specP:=specP);
end;;
ScanC := function(data)
  local str,sout,lines,parts,line,bestS,cands,t,w,j;
  str:=Concatenation(String(p)," ",String(data.D)," ",String(data.kQ-1),"\n");
  for t in [1..data.kQ] do if data.reps[t]<>One(data.Q) then
    str:=Concatenation(str,String(Length(data.wdata[t]))," ");
    for w in data.wdata[t] do for j in [1..data.D] do str:=Concatenation(str,String(IntFFE(w[j]))," "); od; od;
    str:=Concatenation(str,"\n"); fi; od;
  FileString(binf,str); Exec(Concatenation("sh -c '",cbin," ",binf," ",boutf," 0'"));
  sout:=StringFile(boutf); lines:=Filtered(SplitString(sout,"\n"),x->x<>"");
  parts:=Filtered(SplitString(lines[1]," "),x->x<>""); bestS:=Int(parts[2]); cands:=[];
  for line in lines do parts:=Filtered(SplitString(line," "),x->x<>"");
    if Length(parts)>=3 and parts[1]="MIN" and Int(parts[2])=0 then Add(cands,Int(parts[3])); fi; od;
  return [bestS,cands]; end;;
BuildExt := function(data,code)
  local nn,coeffs,c,j; nn:=code; coeffs:=[];
  for j in [1..data.D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  c:=0*data.cs[1];
  for j in [1..data.D] do c:=c+(coeffs[j]*One(GF(p)))*data.cs[data.idx[j]]; od;
  return Extension(data.Q,data.Mod,c); end;;
SSet := function(data,coeffs)
  local inS,t,ok,w,val,j;
  inS:=[];
  for t in [1..data.kQ] do
    if data.reps[t]=One(data.Q) then Add(inS,false);
    else ok:=true;
      for w in data.wdata[t] do val:=Zero(GF(p));
        for j in [1..data.D] do val:=val+coeffs[j]*w[j]; od;
        if val<>Zero(GF(p)) then ok:=false; break; fi; od;
      Add(inS,ok); fi; od;
  return inS; end;;
MassOf := function(data,inS)
  local t,m; m:=0;
  for t in [1..data.kQ] do if inS[t] then m:=m+data.sizes[t]; fi; od;
  return Float(m/Size(data.Q)); end;;
CodeToCoeffs := function(data,code)
  local nn,coeffs,j; nn:=code; coeffs:=[];
  for j in [1..data.D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od; return coeffs; end;;

# build Q2
Q0 := Image(IsomorphismPcGroup(SmallGroup(81,12)));;
d0 := Prepare(Q0);; Q1 := BuildExt(d0,270);;
d1 := Prepare(Q1);; Q2 := BuildExt(d1,261);;
data := Prepare(Q2);;
Print("Q2 order ",Size(Q2)," k ",data.kQ," D ",data.D,"\n");
# find a code in each S0 stratum
reps := [];;
seen := [];;
for code in [1..p^data.D-1] do
  cff := CodeToCoeffs(data,code); inS := SSet(data,cff); s0 := Length(Filtered(inS,x->x));
  if not s0 in seen then Add(seen,s0); Add(reps,code); fi;
  if Length(reps)=3 then break; fi;
od;
Print("stratum representatives ",reps," seen ",seen,"\n");
for code in reps do
  cff := CodeToCoeffs(data,code); inS := SSet(data,cff); s0 := Length(Filtered(inS,x->x));
  M0 := MassOf(data,inS);
  extE := BuildExt(data,code);; dataE := Prepare(extE);;
  specE := SpectrumChild(Q2,data.qcls,data.reps,inS);;
  bc0 := BCof(data.specP,Size(Q2),specE,Size(extE));;
  rE := ScanC(dataE);; s1min := rE[1]; codeE := rE[2][1];
  cffE := CodeToCoeffs(dataE,codeE); inSE := SSet(dataE,cffE); M1 := MassOf(dataE,inSE);
  extF := BuildExt(dataE,codeE);; specF := SpectrumChild(extE,dataE.qcls,dataE.reps,inSE);;
  bc1 := BCof(dataE.specP,Size(extE),specF,Size(extF));;
  Print("S0 ",s0," mass0 ",M0," S1 ",s1min," mass1 ",M1," masssum ",M0+M1,
        " BC0 ",bc0," FR0 ",FR(bc0)," BC1 ",bc1," FR1 ",FR(bc1),"\n");
od;
QUIT;
