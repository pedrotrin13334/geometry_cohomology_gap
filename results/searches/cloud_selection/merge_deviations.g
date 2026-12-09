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


Q := Image(IsomorphismPcGroup(SmallGroup(729,34)));;
data := Prepare(Q);;
targets := [8,26,8,26,16,26,32];;

NaturalStep := function(data, target, nexttarget)
  local res, st, codes, i, code, ext, d2, r2;
  res := RunScan(data, 60);
  st := First(res.strata, x -> x[1] = target and x[2] > 0);
  if st = fail then return fail; fi;
  codes := st[3];
  for i in [1..Minimum(Length(codes), 400)] do
    code := codes[i];
    ext := Extension(data.Q, data.Mod, BuildCocycle(data,code));
    d2 := Prepare(ext);
    if nexttarget = fail then
      return rec(Q:=ext, data:=d2);
    fi;
    r2 := RunScan(d2, 60);
    if First(r2.strata, x -> x[1] = nexttarget and x[2] > 0) <> fail then
      return rec(Q:=ext, data:=d2);
    fi;
  od;
  return fail;
end;;

states := [ rec(Q:=Q, data:=data) ];;
for lev in [1..7] do
  nexttarget := fail;
  if lev < 7 then nexttarget := targets[lev+1]; fi;
  st := NaturalStep(states[lev].data, targets[lev], nexttarget);
  if st = fail then
    Print("CHAIN FAIL at lev ",lev,"\n");
    break;
  fi;
  Add(states, st);
  Print("NAT level ",6+lev," k ",st.data.kQ,"\n");
od;

for j in [1..Length(states)] do
  m := 5+j;
  if m >= 13 then continue; fi;
  Qd := states[j].Q; datad := states[j].data;
  path := [datad.kQ];
  ok := true;
  for lev in [m+1..13] do
    res := RunScan(datad, 100);
    st := First(res.strata, x -> x[2] > 0);
    if st = fail then Print("DEV EMPTY at lev ",lev,"\n"); ok := false; break; fi;
    ss := st[1]; code := st[3][1];
    ext := Extension(datad.Q, datad.Mod, BuildCocycle(datad,code));
    datad := Prepare(ext);
    Add(path, datad.kQ);
    Print("DEV m ",m," lev ",lev," S ",ss," k ",datad.kQ,"\n");
  od;
  if ok then Print("DEVPATH start ",m," path ",path,"\n"); fi;
od;
QUIT;
