# Lookahead cloud tower.
#
# At each level the scanner returns the minimum splitting set S0 and its
# minimising cocycles. Each candidate child is built, and its own
# minimum splitting set S1 is computed by a second scan. The child with
# the smallest S1 is selected, because the two-level class cost is
# k(Q) + (p-1)(1+S0) + (p-1)(1+S1) and S0 is fixed among the minimisers.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
maxSexp := 16;;
maxSecs := 7000;;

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

Prepare := function(Q)
  local P, qcls, kQ, reps, sizes, aexp, cgens, Mod, C, cs, cc, imgs,
        Bo, D, idx, wdata, t, de, t1, t2, w, j, specP;
  P := Pcgs(Q);
  qcls := ConjugacyClasses(Q); kQ := Length(qcls);
  reps := List(qcls, Representative);
  sizes := List(qcls, Size);
  aexp := List(reps, q -> ExponentsOfPcElement(P, q));
  cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q, q)),
                                 r -> ExponentsOfPcElement(P, r)));
  specP := ParentSpectrum(Q, qcls, reps);
  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));
  C := CollectorSQ(Q, Mod, false);
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  Bo := Basis(VectorSpace(GF(p), imgs));
  D := Length(Bo);
  idx := List(Bo, b -> Position(imgs, b));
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
  return rec(Q := Q, P := P, qcls := qcls, kQ := kQ, reps := reps,
             sizes := sizes, Mod := Mod, C := C, cs := cs, cc := cc,
             D := D, idx := idx, wdata := wdata, specP := specP);
end;;

ScanC := function(data, tag)
  local inf, outf, str, sout, lines, parts, line, bestS, cands, t, w, j, e, code;
  inf := Concatenation("/tmp/la_", tag, "_in.txt");
  outf := Concatenation("/tmp/la_", tag, "_out.txt");
  str := Concatenation(String(p), " ", String(data.D), " ",
                       String(data.kQ-1), "\n");
  for t in [1..data.kQ] do
    if data.reps[t] <> One(data.Q) then
      str := Concatenation(str, String(Length(data.wdata[t])), " ");
      for w in data.wdata[t] do
        for j in [1..data.D] do
          str := Concatenation(str, String(IntFFE(w[j])), " ");
        od;
      od;
      str := Concatenation(str, "\n");
    fi;
  od;
  FileString(inf, str);
  Exec(Concatenation("sh -c '", cbin, " ", inf, " ", outf, " 0'"));
  sout := StringFile(outf);
  lines := Filtered(SplitString(sout, "\n"), x -> x <> "");
  parts := Filtered(SplitString(lines[1], " "), x -> x <> "");
  bestS := Int(parts[2]);
  cands := [];
  for line in lines do
    parts := Filtered(SplitString(line, " "), x -> x <> "");
    if Length(parts) >= 3 and parts[1] = "MIN" and Int(parts[2]) = 0 then
      Add(cands, Int(parts[3]));
    fi;
  od;
  return [bestS, cands];
end;;

StepLook := function(Q)
  local data, r, S0, cands, rankQ, NC, positions, i, code, nn, coeffs, c, E, rankE,
        dataE, rE, S1, DE, inS, ok, w, val, specC, bc, bestS1, bestBC, M, C1,
        bestD, bestE, bestCode, bestRank, t, j, t0;
  t0 := Runtime();
  data := Prepare(Q);
  r := ScanC(data, "fdparent");
  S0 := r[1]; cands := r[2];
  Print("LEVEL s ", LogInt(Size(Q),p), " order ", Size(Q), " k ", data.kQ,
        " D ", data.D, " minS0 ", S0, " nmin ", Length(cands), "\n");
  if Length(cands) = 0 then Print("NO CANDIDATES\n"); return fail; fi;
  rankQ := Length(MinimalGeneratingSet(Q));
  NC := 64;
  if Size(Q) > 3^8 then NC := 48; fi;
  if Size(Q) > 3^10 then NC := 32; fi;
  if Size(Q) > 3^12 then NC := 24; fi;
  if Size(Q) > 3^14 then NC := 12; fi;
  bestS1 := -1; bestBC := -2.0; bestD := -1; bestE := fail;
  bestCode := cands[1]; bestRank := -1;
  positions := [];
  if Length(cands) <= NC then
    positions := [1..Length(cands)];
  else
    positions := List([0..NC-1], ii -> 1 + Int(ii*Length(cands)/NC));
  fi;
  for i in positions do
    code := cands[i];
    nn := code; coeffs := [];
    for j in [1..data.D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
    c := 0*data.cs[1];
    for j in [1..data.D] do
      c := c + (coeffs[j]*One(GF(p)))*data.cs[data.idx[j]];
    od;
    E := Extension(data.Q, data.Mod, c);
    rankE := Length(MinimalGeneratingSet(E));
    if rankE <= rankQ then
      dataE := Prepare(E);
      rE := ScanC(dataE, Concatenation("fdchild", String(i)));
      S1 := rE[1];
      DE := dataE.D;
      inS := [];
      for t in [1..data.kQ] do
        if data.reps[t] = One(data.Q) then Add(inS, false);
        else
          ok := true;
          for w in data.wdata[t] do
            val := Zero(GF(p));
            for j in [1..data.D] do val := val + coeffs[j]*w[j]; od;
            if val <> Zero(GF(p)) then ok := false; break; fi;
          od;
          Add(inS, ok);
        fi;
      od;
      specC := SpectrumChild(data.Q, data.qcls, data.reps, inS);
      bc := BCof(data.specP, Size(data.Q), specC, p*Size(data.Q));
      M := 1; C1 := Size(data.Q);
      for t in [1..data.kQ] do
        if inS[t] then
          M := M + data.sizes[t];
          C1 := C1 + Size(data.Q)/data.sizes[t];
        fi;
      od;
      Print("FEAT s ", LogInt(Size(data.Q),p), " code ", code,
            " S0 ", S0, " S1 ", S1, " BC ", bc, " D ", DE,
            " M ", M, " C1 ", C1, " rank ", rankE, "\n");
      if bestS1 = -1 or S1 < bestS1
         or (S1 = bestS1 and bc > bestBC) then
        bestS1 := S1; bestBC := bc; bestD := DE; bestE := E;
        bestCode := code; bestRank := rankE;
      fi;
    fi;
  od;
  if bestE = fail then Print("NO RANK-PRESERVING CANDIDATE\n"); return fail; fi;
  Print("CHOSEN code ", bestCode, " rank ", bestRank, " rankQ ", rankQ,
        " S0 ", S0, " S1 ", bestS1, " childD ", bestD, "\n");
  Print("CHILD k ", data.kQ + (p-1)*(1+S0), " nextk ",
        data.kQ + (p-1)*(1+S0) + (p-1)*(1+bestS1),
        " BC ", bestBC, " stepms ", Runtime()-t0, "\n");
  return bestE;
end;;

Q := Image(IsomorphismPcGroup(SmallGroup(729, 35)));;
Print("BASE SmallGroup(729,35) geometric lookahead\n");
for lev in [1..40] do
  if LogInt(Size(Q),p) > maxSexp then Print("STOP EXP\n"); break; fi;
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  Qnew := StepLook(Q);
  if Qnew = fail then break; fi;
  Q := Qnew;
od;
Print("LOOKAHEAD TOWER END\n");
QUIT;
