# Fast cloud-guided central C_p tower.
#
# The splitting set S(alpha) is computed from the collected cocycle
# tails, without building the extension. For each class C of Q with
# representative q and centralizer generators r, the pairing value is
# linear in the cocycle vector. Hence the whole H^2 scan is linear
# algebra over F_p^D.
#
# Tie-break modes:
#   1 = smallest code among the minimal |S| (no Fisher)
#   2 = largest Bhattacharyya overlap (most cloud-preserving)
#   3 = smallest Bhattacharyya overlap (least cloud-preserving)

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
mode := 2;;
maxD := 13;;
maxSexp := 11;;
maxSecs := 10800;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting2";;
binf := "/tmp/t12c_in.txt";; boutf := "/tmp/t12c_out.txt";;

WordOf := function(a)
  local w, i;
  w := [];
  for i in [1..Length(a)] do
    if a[i] <> 0 then Add(w, i); Add(w, a[i]); fi;
  od;
  return w;
end;;

AlphaVal := function(c, t)
  local s, i;
  s := Zero(GF(p));
  for i in [1..Length(t)] do
    if IsBound(t[i]) then
      s := s + c[i] * t[i][1][1];
    fi;
  od;
  return s;
end;;

AddShell := function(spec, c, m)
  local i;
  for i in [1..Length(spec)] do
    if spec[i][1] = c then
      spec[i][2] := spec[i][2] + m;
      return;
    fi;
  od;
  Add(spec, [c, m]);
end;;

SortSpec := function(spec)
  Sort(spec, function(a,b) return a[1] < b[1]; end);
  return spec;
end;;

SpectrumChild := function(Q, qcls, reps, inS)
  local spec, t, q, sz, c;
  spec := [[p*Size(Q), p]];
  for t in [1..Length(qcls)] do
    q := reps[t];
    if q <> One(Q) then
      sz := Size(qcls[t]);
      c := Size(Q)/sz;
      if inS[t] then c := p*c; fi;
      AddShell(spec, c, p*sz);
    fi;
  od;
  return SortSpec(spec);
end;;

ParentSpectrum := function(Q, qcls, reps)
  local spec, t, q, sz, c;
  spec := [[Size(Q), 1]];
  for t in [1..Length(qcls)] do
    q := reps[t];
    if q <> One(Q) then
      sz := Size(qcls[t]);
      c := Size(Q)/sz;
      AddShell(spec, c, sz);
    fi;
  od;
  return SortSpec(spec);
end;;

BCof := function(specP, nP, specC, nC)
  local i, j, bc;
  bc := 0.0;
  for i in [1..Length(specP)] do
    for j in [1..Length(specC)] do
      if specP[i][1] = specC[j][1] then
        bc := bc + Sqrt(Float(specP[i][2]/nP)*Float(specC[j][2]/nC));
      fi;
    od;
  od;
  return bc;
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

Prepare := function(Q)
  local P,qcls,kQ,reps,sizes,aexp,cgens,Mod,C,cs,cc,imgs,V,D,Bo,idx,wdata,t,q,de,t1,t2,w,j,list;
  P:=Pcgs(Q); qcls:=ConjugacyClasses(Q); kQ:=Length(qcls);
  reps:=List(qcls,Representative); sizes:=List(qcls,Size);
  aexp:=List(reps,q->ExponentsOfPcElement(P,q));
  cgens:=List(reps,q->List(GeneratorsOfGroup(Centralizer(Q,q)),r->ExponentsOfPcElement(P,r)));
  Mod:=GModuleByMats(List(P,x->IdentityMat(1,GF(p))),GF(p));
  C:=CollectorSQ(Q,Mod,false);
  cs:=TwoCocycles(Q,Mod); cc:=TwoCohomology(Q,Mod);
  imgs:=List(cs,x->Image(cc.cohom,x));
  V:=VectorSpace(GF(p),imgs); D:=Dimension(V); Bo:=Basis(V);
  idx:=List(Bo,b->Position(imgs,b));
  wdata:=[];
  for t in [1..kQ] do
    q:=reps[t]; list:=[];
    for de in cgens[t] do
      t1:=CollectedWordSQ(C,WordOf(aexp[t]),WordOf(de)).tail;
      t2:=CollectedWordSQ(C,WordOf(de),WordOf(aexp[t])).tail;
      w:=[];
      for j in [1..D] do Add(w,AlphaVal(cs[idx[j]],t1)-AlphaVal(cs[idx[j]],t2)); od;
      Add(list,w);
    od;
    Add(wdata,list);
  od;
  return rec(Q:=Q,P:=P,qcls:=qcls,kQ:=kQ,reps:=reps,sizes:=sizes,aexp:=aexp,cgens:=cgens,Mod:=Mod,cs:=cs,cc:=cc,idx:=idx,D:=D,wdata:=wdata);
end;;
SpectrumOf := function(data)
  local ranks,t,spec;
  ranks:=[];
  for t in [1..data.kQ] do
    if data.reps[t]=One(data.Q) then Add(ranks,-1);
    elif Length(data.wdata[t])=0 then Add(ranks,0);
    else Add(ranks,Dimension(Subspace(GF(p)^data.D,data.wdata[t]))); fi;
  od;
  spec:=List([0..data.D],r->Length(Filtered(ranks,x->x=r)));
  return rec(spec:=spec,forced:=spec[1],D:=data.D,k:=data.kQ);
end;;
HDim := function(Q)
  local P,Mod,cs,cc,imgs,V;
  P:=Pcgs(Q);
  Mod:=GModuleByMats(List(P,x->IdentityMat(1,GF(p))),GF(p));
  cs:=TwoCocycles(Q,Mod); cc:=TwoCohomology(Q,Mod);
  imgs:=List(cs,x->Image(cc.cohom,x));
  V:=VectorSpace(GF(p),imgs);
  return Dimension(V);
end;;
BuildCocycle := function(data,code)
  local nn,coeffs,j,c;
  nn:=code; coeffs:=[];
  for j in [1..data.D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  c:=0*data.cs[1];
  for j in [1..data.D] do c:=c+(coeffs[j]*One(GF(p)))*data.cs[data.idx[j]]; od;
  return c;
end;;
ChooseScreened := function(Q,data,bestS,cands)
  local maxDval,DElist,code,extE,DE,chosen,scoreList,score,forcedE,resE,dE,sE,survivors,cap;
  # screen: compute D(E) for every returned minimal code
  DElist:=[];
  for code in cands do
    extE:=Extension(Q,data.Mod,BuildCocycle(data,code));
    DE:=HDim(extE);
    Add(DElist,[code,DE,extE]);
  od;
  maxDval:=Maximum(List(DElist,x->x[2]));
  survivors:=Filtered(DElist,x->x[2]=maxDval);
  # fully evaluate at most 8 survivors: forced count and next min split
  cap:=Minimum(Length(survivors),8);
  scoreList:=[];
  for code in [1..cap] do
    extE:=survivors[code][3];
    dE:=Prepare(extE);
    sE:=SpectrumOf(dE);
    resE:=ScanC(dE);
    forcedE:=sE.forced;
    Add(scoreList,[forcedE,resE[1],survivors[code][1],survivors[code][2],extE,sE,dE]);
  od;
  Sort(scoreList,function(a,b)
    if a[1]<>b[1] then return a[1]<b[1]; fi;
    if a[2]<>b[2] then return a[2]<b[2]; fi;
    return a[3]<b[3];
  end);
  score:=scoreList[1];
  return rec(forced:=score[1],minS:=score[2],code:=score[3],DE:=score[4],ext:=score[5],spec:=score[6],data:=score[7]);
end;;

ChooseExact := function(Q,data,bestS,cands)
  local code,extE,scoreList,score,resE,dE,sE;
  scoreList:=[];
  for code in cands do
    if Runtime() > maxSecs*1000 then Print("EXACT STOP TIME\n"); break; fi;
    extE:=Extension(Q,data.Mod,BuildCocycle(data,code));
    dE:=Prepare(extE);
    sE:=SpectrumOf(dE);
    resE:=ScanC(dE);
    Print("EXACT code ",code," kE ",sE.k," DE ",sE.D," forcedE ",sE.forced," minS_E ",resE[1],"\n"); Add(scoreList,[resE[1],sE.forced,code,extE,sE,dE]);
  od;
  Sort(scoreList,function(a,b)
    if a[1]<>b[1] then return a[1]<b[1]; fi;
    if a[2]<>b[2] then return a[2]<b[2]; fi;
    return a[3]<b[3];
  end);
  score:=scoreList[1];
  return rec(minS:=score[1],forced:=score[2],code:=score[3],DE:=0,ext:=score[4],spec:=score[5],data:=score[6]);
end;;
Q:=Image(IsomorphismPcGroup(SmallGroup(729,34)));;
Print("GLUE BASE 729,34\n");
cachedQ:=fail;;
for lev in [1..40] do
  if LogInt(Size(Q),p) > maxSexp then Print("STOP EXP\n"); break; fi;
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  if cachedQ<>fail and cachedQ=Q then data:=cachedData; else data:=Prepare(Q); fi;
  baseSpec:=SpectrumOf(data);
  Print("LEVEL s ",LogInt(Size(Q),p)," order ",Size(Q)," k ",data.kQ," forced ",baseSpec.forced," spec ",baseSpec.spec,"\n");
  res:=ScanC(data); bestS:=res[1]; cands:=res[2];
  Print("SCAN minS ",bestS," ncands ",Length(cands),"\n");
  if LogInt(Size(Q),p) < 11 then ch:=ChooseScreened(Q,data,bestS,cands); else ch:=ChooseExact(Q,data,bestS,cands); fi;
  Print("CHOSEN code ",ch.code," DE ",ch.DE," forcedE ",ch.forced," minS_E ",ch.minS," childk ",data.kQ+(p-1)*(1+bestS)," childspec ",ch.spec.spec,"\n");
  Q:=ch.ext; cachedQ:=Q; cachedData:=ch.data;
od;
QUIT;
