# Capacity-guided cloud tower.
#
# Option A construction: keep enough cohomology at every level. The C
# scanner returns a spread of minimising cocycles for the splitting set.
# Each candidate child is then ranked by dim H^2(child, F_p), so the
# extension with the most cohomological room is selected. The class
# count is minimal at every level by construction.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
inf := "/tmp/scan_in_floor12.txt";;
outf := "/tmp/scan_out_floor12.txt";;
maxSexp := 20;;
maxSecs := 7000;;
NCAND := 64;;

AddShell := function(spec, c, m)
  local i;
  for i in [1..Length(spec)] do
    if spec[i][1] = c then spec[i][2] := spec[i][2] + m; return; fi;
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
      sz := Size(qcls[t]); c := Size(Q)/sz;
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
      sz := Size(qcls[t]); c := Size(Q)/sz;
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
    if IsBound(t[i]) then s := s + c[i] * t[i][1][1]; fi;
  od;
  return s;
end;;
H2Dim := function(Q)
  local Mod, cs, cc;
  Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  if Length(cs) = 0 then return 0; fi;
  return Dimension(VectorSpace(GF(p), List(cs, c -> Image(cc.cohom, c))));
end;;

StepCap := function(Q)
  local P, n, qcls, kQ, reps, sizes, aexp, cgens, Mod, C, cs, cc,
        imgs, V, D, Bo, idx, wdata, t, q, de, t1, t2, w, j, str,
        sout, lines, parts, bestS, nmins, cands, line, code, rankQ,
        idxTry, codeTry, nn, coeffs, c, extTry, rankTry, dTry,
        inS, ok, val, specC, bcTry, bestD, bestBC, bestInS, bestSpecC,
        chosen, chosenExt, chosenRank, Scls, k, t0, ntried, bcline, ncand,
        fisher, maint, anyD, chosenRec, eTry, candRec, chosenE;

  t0 := Runtime();
  P := Pcgs(Q); n := Length(P);
  qcls := ConjugacyClasses(Q); kQ := Length(qcls);
  reps := List(qcls, Representative);
  sizes := List(qcls, Size);
  aexp := List(reps, q -> ExponentsOfPcElement(P, q));
  cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q, q)),
                                 r -> ExponentsOfPcElement(P, r)));
  Print("LEVEL s ", LogInt(Size(Q),p), " order ", Size(Q), " k ", kQ,
        " rank ", Length(MinimalGeneratingSet(Q)), "\n");
  specP := ParentSpectrum(Q, qcls, reps);
  Print("PARENTCLOUD ", specP, "\n");

  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));
  C := CollectorSQ(Q, Mod, false);
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  V := VectorSpace(GF(p), imgs);
  D := Dimension(V);
  Bo := Basis(V); idx := List(Bo, b -> Position(imgs, b));
  Print("H2DIM ", D, " setupms ", Runtime()-t0, "\n");

  wdata := [];
  for t in [1..kQ] do
    w := [];
    for de in cgens[t] do
      t1 := CollectedWordSQ(C, WordOf(aexp[t]), WordOf(de)).tail;
      t2 := CollectedWordSQ(C, WordOf(de), WordOf(aexp[t])).tail;
      Add(w, List([1..D], j -> AlphaVal(cs[idx[j]], t1)
                                  - AlphaVal(cs[idx[j]], t2)));
    od;
    Add(wdata, w);
  od;

  str := Concatenation(String(p), " ", String(D), " ", String(kQ-1), "\n");
  for t in [1..kQ] do
    if reps[t] <> One(Q) then
      str := Concatenation(str, String(Length(wdata[t])), " ");
      for w in wdata[t] do
        for j in [1..D] do
          str := Concatenation(str, String(IntFFE(w[j])), " ");
        od;
      od;
      str := Concatenation(str, "\n");
    fi;
  od;
  FileString(inf, str);
  Exec(Concatenation("sh -c '", cbin, " ", inf, " ", outf, " 2'"));
  sout := StringFile(outf);
  lines := Filtered(SplitString(sout, "\n"), x -> x <> "");
  parts := Filtered(SplitString(lines[1], " "), x -> x <> "");
  bestS := Int(parts[2]);
  nmins := 0;
  cands := [];
  for line in lines do
    parts := Filtered(SplitString(line, " "), x -> x <> "");
    if Length(parts) >= 4 and parts[1] = "EXCESS" and Int(parts[2]) = 0 then
      nmins := Int(parts[4]);
    fi;
    if Length(parts) >= 3 and parts[1] = "MIN" then
      Add(cands, [Int(parts[2]), Int(parts[3])]);
    fi;
  od;
  Print("SCAN minS ", bestS, " nmin ", nmins, " candidates ", Length(cands),
        " scanms ", Runtime()-t0, "\n");

  rankQ := Length(MinimalGeneratingSet(Q));
  ncand := 64;
  if Size(Q) > 3^7 then ncand := 32; fi;
  if Size(Q) > 3^9 then ncand := 16; fi;
  if Size(Q) > 3^11 then ncand := 8; fi;
  fisher := fail; maint := fail; anyD := fail; ntried := 0;
  for idxTry in [1..Minimum(Length(cands), ncand)] do
    eTry := cands[idxTry][1]; codeTry := cands[idxTry][2];
    nn := codeTry; coeffs := [];
    for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
    c := 0*cs[1];
    for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
    extTry := Extension(Q, Mod, c);
    rankTry := Length(MinimalGeneratingSet(extTry));
    ntried := ntried + 1;
    if rankTry <= rankQ then
      dTry := H2Dim(extTry);
      inS := [];
      for t in [1..kQ] do
        if reps[t] = One(Q) then Add(inS, false);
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
      specC := SpectrumChild(Q, qcls, reps, inS);
      bcTry := BCof(specP, Size(Q), specC, p*Size(Q));
      candRec := [codeTry, eTry, dTry, bcTry];
      if fisher = fail or bcTry > fisher[4]
         or (bcTry = fisher[4] and eTry < fisher[2])
         or (bcTry = fisher[4] and eTry = fisher[2] and dTry > fisher[3]) then
        fisher := candRec;
      fi;
      if dTry >= D then
        if maint = fail or bcTry > maint[4]
           or (bcTry = maint[4] and eTry < maint[2])
           or (bcTry = maint[4] and eTry = maint[2] and dTry > maint[3]) then
          maint := candRec;
        fi;
      fi;
      if anyD = fail or dTry > anyD[3]
         or (dTry = anyD[3] and eTry < anyD[2])
         or (dTry = anyD[3] and eTry = anyD[2] and bcTry > anyD[4]) then
        anyD := candRec;
      fi;
    fi;
  od;
  if fisher <> fail and fisher[3] >= D then
    chosenRec := fisher;
  elif maint <> fail then
    chosenRec := maint;
  elif anyD <> fail then
    chosenRec := anyD;
  else
    chosenRec := [cands[1][2], cands[1][1], -1, -1.0];
  fi;
  chosen := chosenRec[1]; chosenE := chosenRec[2];
  nn := chosen; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*cs[1];
  for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  chosenExt := Extension(Q, Mod, c);
  chosenRank := Length(MinimalGeneratingSet(chosenExt));
  bestD := H2Dim(chosenExt);
  bestInS := [];
  for t in [1..kQ] do
    if reps[t] = One(Q) then Add(bestInS, false);
    else
      ok := true;
      for w in wdata[t] do
        val := Zero(GF(p));
        for j in [1..D] do val := val + coeffs[j]*w[j]; od;
        if val <> Zero(GF(p)) then ok := false; break; fi;
      od;
      Add(bestInS, ok);
    fi;
  od;
  bestSpecC := SpectrumChild(Q, qcls, reps, bestInS);
  bestBC := BCof(specP, Size(Q), bestSpecC, p*Size(Q));
  Scls := [];
  for t in [1..kQ] do
    if bestInS[t] then Add(Scls, [sizes[t], Size(Q)/sizes[t]]); fi;
  od;
  k := kQ + (p-1)*(1+bestS+chosenE);
  Print("CHOSEN code ", chosen, " e ", chosenE, " rank ", chosenRank,
        " rankQ ", rankQ, " tried ", ntried, " childD ", bestD, "\n");
  Print("CHILD k ", k, " S ", bestS+chosenE, " Sdesc ", Scls, "\n");
  Print("CHILDCLOUD ", bestSpecC, "\n");
  Print("BC ", bestBC, " HELLINGER2 ", 1.0-bestBC, " stepms ", Runtime()-t0,
        "\n");
  return chosenExt;
end;;

Q := Image(IsomorphismPcGroup(SmallGroup(81, 12)));;
Print("BASE SmallGroup(81,12) floor\n");
for lev in [1..40] do
  if LogInt(Size(Q),p) > maxSexp then Print("STOP EXP\n"); break; fi;
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  Qnew := StepCap(Q);
  if Qnew = fail then break; fi;
  Q := Qnew;
od;
Print("CAPACITY TOWER END\n");
QUIT;
