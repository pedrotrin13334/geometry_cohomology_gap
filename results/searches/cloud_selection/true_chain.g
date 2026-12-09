# Verify that the natural Nottingham quotient tower is a central C_p
# chain inside the cloud lift calculus.
#
# N_6 = SmallGroup(729,34), k=41.  The natural class numbers from the
# abundance table give the natural step splits
#   n=6:  (59-41-2)/2  = 8
#   n=7:  (113-59-2)/2 = 26
#   n=8:  (131-113-2)/2 = 8
#   n=9:  (185-131-2)/2 = 26
#   n=10: (219-185-2)/2 = 16
#   n=11: (273-219-2)/2 = 26
#   n=12: (339-273-2)/2 = 32
# If each natural step is a central C_p extension, the scan of the
# current group must contain a stratum with that split, and one of its
# cocycles must lead to a child whose own scan contains the next one.
# The script searches the chain depth first, testing at most maxCodes
# cocycles per stratum.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
maxCodes := 160;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting_big";;
binf := "/tmp/nat_in.txt";; boutf := "/tmp/nat_out.txt";;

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

BuildCocycle := function(data,code)
  local nn,coeffs,j,c;
  nn:=code; coeffs:=[];
  for j in [1..data.D] do Add(coeffs,nn mod p); nn:=QuoInt(nn,p); od;
  c:=0*data.cs[1];
  for j in [1..data.D] do c:=c+(coeffs[j]*One(GF(p)))*data.cs[data.idx[j]]; od;
  return c;
end;;

RunScan := function(data, emax)
  local str,sout,lines,parts,line,strata,bestS,e,cur;
  str:=Concatenation(String(p)," ",String(data.D)," ",String(data.kQ-1),"\n");
  for t in [1..data.kQ] do if data.reps[t]<>One(data.Q) then
    str:=Concatenation(str,String(Length(data.wdata[t]))," ");
    for w in data.wdata[t] do for j in [1..data.D] do str:=Concatenation(str,String(IntFFE(w[j]))," "); od; od;
    str:=Concatenation(str,"\n");
  fi; od;
  FileString(binf,str);
  Exec(Concatenation("sh -c '",cbin," ",binf," ",boutf," ",String(emax),"'"));
  sout:=StringFile(boutf);
  lines:=Filtered(SplitString(sout,"\n"),x->x<>"");
  parts:=Filtered(SplitString(lines[1]," "),x->x<>"");
  bestS:=Int(parts[2]);
  strata:=[];
  for line in lines do
    parts:=Filtered(SplitString(line," "),x->x<>"");
    if Length(parts)>=4 and parts[1]="EXCESS" then
      e:=Int(parts[2]); cur:=Int(parts[4]);
      Add(strata,[bestS+e,cur,[]]);
    elif Length(parts)>=3 and parts[1]="MIN" then
      if Length(strata)>0 then Add(strata[Length(strata)][3],Int(parts[3])); fi;
    fi;
  od;
  return rec(bestS:=bestS,strata:=strata);
end;;

Chain := function(data, res, targets, lev)
  local st, codes, i, code, ext, d2, r2, nxt;
  if lev > Length(targets) then
    Print("CHAIN COMPLETE\n");
    return true;
  fi;
  st := First(res.strata, s -> s[1] = targets[lev] and s[2] > 0);
  if st = fail then
    Print("MISSING S ",targets[lev]," at level ",lev,"\n");
    return false;
  fi;
  codes := st[3];
  Print("LEV ",lev," order ",Size(data.Q)," k ",data.kQ," target S ",targets[lev],
        " ncodes ",Length(codes),"\n");
  for i in [1..Minimum(Length(codes),maxCodes)] do
    code := codes[i];
    ext := Extension(data.Q, data.Mod, BuildCocycle(data,code));
    d2 := Prepare(ext);
    r2 := RunScan(d2, 40);
    nxt := fail;
    if lev < Length(targets) then
      if First(r2.strata, s -> s[1] = targets[lev+1] and s[2] > 0) <> fail then
        nxt := true;
      fi;
    else
      nxt := true;
    fi;
    if nxt = true then
      Print("TRY code ",code," i ",i," childorder ",Size(ext)," childk ",d2.kQ,
            " minsplit ",r2.bestS,"\n");
      if Chain(d2, r2, targets, lev+1) then return true; fi;
    fi;
    if i mod 16 = 0 then Print("... tested ",i," of ",Length(codes),"\n"); fi;
  od;
  Print("NO CODE AT LEV ",lev,"\n");
  return false;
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

NaturalStep2 := function(data, target, nexttarget)
  local res, st, codes, i, code, ext, d2, r2;
  res := RunScan(data, 60);
  st := First(res.strata, x -> x[1] = target and x[2] > 0);
  if st = fail then return fail; fi;
  codes := st[3];
  for i in [1..Minimum(Length(codes), 400)] do
    code := codes[i];
    ext := Extension(data.Q, data.Mod, BuildCocycle(data,code));
    d2 := Prepare(ext);
    r2 := RunScan(d2, 60);
    if nexttarget = fail or First(r2.strata, x -> x[1] = nexttarget and x[2] > 0) <> fail then
      return rec(Q:=ext, data:=d2, res:=r2, code:=code);
    fi;
  od;
  return fail;
end;;
Read("nott_perms_10.g");;
G9 := Group(NOTT_GENS);;
Q9 := Image(IsomorphismPcGroup(G9));;
data9 := Prepare(Q9);;
spec9 := SpectrumOf(data9);;
Print("TRUE N9 size ",Size(Q9)," k ",data9.kQ," D ",data9.D," spectrum ",spec9.spec,"\n");
res9 := RunScan(data9, 60);;
for st in res9.strata do if st[2]>0 then Print("TRUE N9 STRAT S ",st[1]," count ",st[2],"\n"); fi; od;

targets9 := [26,16,26,32];;
states := [ rec(Q:=Q9, data:=data9, res:=res9) ];;
for lev in [1..4] do
  nt := fail;;
  if lev < 4 then nt := targets9[lev+1]; fi;
  st := NaturalStep2(states[lev].data, targets9[lev], nt);
  if st = fail then Print("TRUE CHAIN FAIL at lev ",lev,"\n"); break; fi;
  Add(states, st);
  Print("TRUE NAT level ",9+lev," k ",st.data.kQ," code ",st.code," minS ",st.res.bestS,"\n");
  for x in st.res.strata do
    if x[2]>0 then Print("  TRUE STRAT S ",x[1]," count ",x[2],"\n"); fi;
  od;
od;

if Length(states) >= 4 then
  Print("TRUE N12 deviations from k ",states[4].data.kQ,"\n");
  res12 := states[4].res;;
  for x in res12.strata do
    if x[2]>0 then Print("  N12 STRAT S ",x[1]," count ",x[2],"\n"); fi;
  od;
  minst := First(res12.strata, x -> x[2] > 0);;
  Print("TRUE N12 MIN S ",minst[1],"\n");
  code := minst[3][1];
  ext := Extension(states[4].data.Q, states[4].data.Mod, BuildCocycle(states[4].data,code));
  datad := Prepare(ext);
  path := [states[4].data.kQ, datad.kQ];;
  Print("N12 DEVIATION first child k ",datad.kQ," S ",minst[1],"\n");
  for lev in [14..15] do
    res := RunScan(datad, 120);
    st := First(res.strata, x -> x[2] > 0);
    ss := st[1]; code := st[3][1];
    ext := Extension(datad.Q, datad.Mod, BuildCocycle(datad,code));
    datad := Prepare(ext);
    Add(path, datad.kQ);
    Print("N12 DEV level ",lev," S ",ss," k ",datad.kQ,"\n");
  od;
  Print("TRUE N12 DEVIATION PATH ",path,"\n");
fi;
QUIT;
