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
mode := 4;;
lookK := 8;;
maxD := 13;;
maxSexp := 24;;
maxSecs := 18000;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting_big";;
binf := "/tmp/t12l_in.txt";; boutf := "/tmp/t12l_out.txt";;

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

MinSplitOf := function(E)
  local P, n, qcls, kQ, reps, sizes, aexp, cgens, Mod, C, cs, cc,
        imgs, V, D, Bo, idx, wdata, t, q, de, t1, t2, w, j, res, list;
  P := Pcgs(E); n := Length(P);
  qcls := ConjugacyClasses(E); kQ := Length(qcls);
  reps := List(qcls, Representative);
  sizes := List(qcls, Size);
  aexp := List(reps, q -> ExponentsOfPcElement(P, q));
  cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(E, q)),
                                 r -> ExponentsOfPcElement(P, r)));
  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));
  C := CollectorSQ(E, Mod, false);
  cs := TwoCocycles(E, Mod);
  cc := TwoCohomology(E, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  V := VectorSpace(GF(p), imgs);
  D := Dimension(V);
  Bo := Basis(V); idx := List(Bo, b -> Position(imgs, b));
  wdata := [];
  for t in [1..kQ] do
    q := reps[t];
    list := [];
    for de in cgens[t] do
      t1 := CollectedWordSQ(C, WordOf(aexp[t]), WordOf(de)).tail;
      t2 := CollectedWordSQ(C, WordOf(de), WordOf(aexp[t])).tail;
      w := [];
      for j in [1..D] do
        Add(w, AlphaVal(cs[idx[j]], t1) - AlphaVal(cs[idx[j]], t2));
      od;
      Add(list, w);
    od;
    Add(wdata, list);
  od;
  res := ScanC(rec(Q:=E, kQ:=kQ, reps:=reps, wdata:=wdata, D:=D));
  return res[1];
end;;

StepFast := function(Q)
  local P, n, qcls, kQ, reps, sizes, aexp, cgens, Mod, C, cs, cc,
        imgs, V, D, Bo, idx, dmod, wdata, t, q, de, t1, t2, w, j,
        res, mincodes, total, bestS, bestcodes, code, nn, coeffs, Scls, S, specP,
        bc, bestBC, chosen, inS, list, val, ok, k, specC, rank, c,
        ext, t0, rankQ, codeTry, extTry, rankTry, firstExt, firstCode,
        firstRank, idxTry, ntry, bestNext, nxt;

  t0 := Runtime();
  P := Pcgs(Q); n := Length(P);
  qcls := ConjugacyClasses(Q); kQ := Length(qcls);
  reps := List(qcls, Representative);
  sizes := List(qcls, Size);
  aexp := List(reps, q -> ExponentsOfPcElement(P, q));
  cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q, q)),
                                 r -> ExponentsOfPcElement(P, r)));
  Print("LEVEL s ", LogInt(Size(Q),p), " order ", Size(Q), " k ", kQ,
        " forced ", Length(Filtered([1..kQ], t -> IsCyclic(Centralizer(Q,reps[t]))
              and Size(Subgroup(Q,[reps[t]])) = Size(Centralizer(Q,reps[t])))), "\n");
  specP := ParentSpectrum(Q, qcls, reps);
  Print("PARENTCLOUD ", specP, "\n");

  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));
  C := CollectorSQ(Q, Mod, false);
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  V := VectorSpace(GF(p), imgs);
  D := Dimension(V);
  Print("H2DIM ", D, " cands ", p^D - 1, " setupms ", Runtime()-t0, "\n");
  if D > maxD then Print("STOP DIM\n"); return fail; fi;
  Bo := Basis(V); idx := List(Bo, b -> Position(imgs, b));

  wdata := [];
  for t in [1..kQ] do
    q := reps[t];
    list := [];
    for de in cgens[t] do
      t1 := CollectedWordSQ(C, WordOf(aexp[t]), WordOf(de)).tail;
      t2 := CollectedWordSQ(C, WordOf(de), WordOf(aexp[t])).tail;
      w := [];
      for j in [1..D] do
        Add(w, AlphaVal(cs[idx[j]], t1) - AlphaVal(cs[idx[j]], t2));
      od;
      Add(list, w);
    od;
    Add(wdata, list);
  od;
  Print("TAILMS ", Runtime()-t0, "\n");

  res := ScanC(rec(Q:=Q, kQ:=kQ, reps:=reps, wdata:=wdata, D:=D));
  bestS := res[1]; mincodes := res[2];
  bestcodes := []; bestBC := -2.0;
  for code in mincodes do
    nn := code; coeffs := [];
    for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
    inS := [];
    for t in [1..kQ] do
      if reps[t] = One(Q) then
        Add(inS, false);
      else
        ok := true;
        for w in wdata[t] do
          val := Zero(GF(p));
          for j in [1..D] do val := val + coeffs[j]*w[j]; od;
          if val <> Zero(GF(p)) then ok := false; break; fi;
        od;
        Add(inS, ok);
      fi;
    od;
    if mode = 1 then
      Add(bestcodes, code);
    else
      specC := SpectrumChild(Q, qcls, reps, inS);
      bc := BCof(specP, Size(Q), specC, p*Size(Q));
      if bestBC = -2.0
         or (mode = 2 and bc > bestBC)
         or (mode = 3 and bc < bestBC) then
        bestBC := bc; bestcodes := [code];
      elif bc = bestBC then
        Add(bestcodes, code);
      fi;
    fi;
  od;
  if Length(bestcodes) = 0 then bestcodes := mincodes; fi;
  Print("SCAN minS ", bestS, " nmin ", Length(bestcodes), " bestBC ", bestBC,
        " ms ", Runtime()-t0, "\n");

  rankQ := Length(MinimalGeneratingSet(Q));
  firstCode := bestcodes[1];
  firstExt := fail; firstRank := -1;
  chosen := firstCode; ext := fail; rank := -1; ntry := 0;
  if mode = 4 then
    bestNext := fail;
    for idxTry in [1..Minimum(Length(bestcodes), lookK)] do
      codeTry := bestcodes[idxTry];
      nn := codeTry; coeffs := [];
      for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
      c := 0*cs[1];
      for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
      extTry := Extension(Q, Mod, c);
      rankTry := Length(MinimalGeneratingSet(extTry));
      ntry := ntry + 1;
      if idxTry = 1 then firstExt := extTry; firstRank := rankTry; fi;
      if rankTry <= rankQ then
        nxt := MinSplitOf(extTry);
        Print("LOOK code ", codeTry, " nextS ", nxt, " rank ", rankTry, "\n");
        if bestNext = fail or nxt < bestNext then
          bestNext := nxt; chosen := codeTry; ext := extTry; rank := rankTry;
        fi;
      fi;
    od;
    if ext = fail then
      chosen := firstCode; ext := firstExt; rank := firstRank;
    fi;
  else
    for idxTry in [1..Minimum(Length(bestcodes), 8)] do
      codeTry := bestcodes[idxTry];
      nn := codeTry; coeffs := [];
      for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
      c := 0*cs[1];
      for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
      extTry := Extension(Q, Mod, c);
      rankTry := Length(MinimalGeneratingSet(extTry));
      ntry := ntry + 1;
      if idxTry = 1 then firstExt := extTry; firstRank := rankTry; fi;
      if rankTry <= rankQ then
        chosen := codeTry; ext := extTry; rank := rankTry; break;
      fi;
    od;
    if rank > rankQ or ext = fail then
      chosen := firstCode; ext := firstExt; rank := firstRank;
    fi;
  fi;
  nn := chosen; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  Print("CHOSEN code ", chosen, " coeffs ", coeffs, " rank ", rank,
        " rankQ ", rankQ, " tries ", ntry, " childorder ", Size(ext), "\n");
  inS := [];
  for t in [1..kQ] do
    if reps[t] = One(Q) then
      Add(inS, false);
    else
      ok := true;
      for w in wdata[t] do
        val := Zero(GF(p));
        for j in [1..D] do val := val + coeffs[j]*w[j]; od;
        if val <> Zero(GF(p)) then ok := false; break; fi;
      od;
      Add(inS, ok);
    fi;
  od;
  Scls := [];
  for t in [1..kQ] do
    if inS[t] then Add(Scls, [sizes[t], Size(Q)/sizes[t]]); fi;
  od;
  specC := SpectrumChild(Q, qcls, reps, inS);
  bc := BCof(specP, Size(Q), specC, p*Size(Q));
  k := kQ + (p-1)*(1+bestS);
  Print("CHILD k ", k, " S ", bestS, " Sdesc ", Scls, "\n");
  Print("CHILDCLOUD ", specC, "\n");
  Print("BC ", bc, " HELLINGER2 ", 1.0-bc, " stepms ", Runtime()-t0, "\n");
  return ext;
end;;

Q := Image(IsomorphismPcGroup(SmallGroup(81, 12)));;
Print("BASE SmallGroup(81,12)\n");
for lev in [1..40] do
  if LogInt(Size(Q),p) > maxSexp then Print("STOP EXP\n"); break; fi;
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  Qnew := StepFast(Q);
  if Qnew = fail then break; fi;
  Q := Qnew;
od;
Print("FAST TOWER END\n");
QUIT;
