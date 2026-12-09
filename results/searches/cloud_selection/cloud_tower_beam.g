# Beam search over group paths.
#
# The beam keeps B groups at each level. Every group expands its best
# lookahead children: each candidate child E is built, and its own
# minimum splitting set S1 is computed. Children are ranked by the
# predicted next-level class number k(E) + (p-1)(1+S1), and the best B
# survive. This keeps paths that look slightly worse now but have a
# much cheaper next level.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
cbin := "/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting";;
binf := "/tmp/be_scan_in.txt";;
boutf := "/tmp/be_scan_out.txt";;
B := 3;;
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

KeyOf := function(Q)
  if IdGroupsAvailable(Size(Q)) then
    return String(IdGroup(Q));
  fi;
  return Concatenation(String(Size(Q)), "_",
         String(NilpotencyClassOfGroup(Q)), "_", String(Exponent(Q)),
         "_", String(List(Pcgs(Q), Order)));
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

ScanC := function(data)
  local str, sout, lines, parts, line, bestS, cands, t, w, j;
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
  FileString(binf, str);
  Exec(Concatenation("sh -c '", cbin, " ", binf, " ", boutf, " 0'"));
  sout := StringFile(boutf);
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

BuildExt := function(data, code)
  local nn, coeffs, c, j;
  nn := code; coeffs := [];
  for j in [1..data.D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*data.cs[1];
  for j in [1..data.D] do
    c := c + (coeffs[j]*One(GF(p)))*data.cs[data.idx[j]];
  od;
  return Extension(data.Q, data.Mod, c);
end;;

BeamStep := function(beam, s)
  local children, pidx, P, data, r, S0, cands, NC, positions, i, code,
        E, rankE, dataE, rE, S1, kE, score, candRec, child, j, t0, keys, key;
  t0 := Runtime();
  children := [];
  for pidx in [1..Length(beam)] do
    P := beam[pidx];
    data := Prepare(P.Q);
    r := ScanC(data);
    S0 := r[1]; cands := r[2];
    NC := 6;
    if Size(P.Q) > 3^6 then NC := 4; fi;
    if Size(P.Q) > 3^8 then NC := 3; fi;
    if Size(P.Q) > 3^10 then NC := 2; fi;
    if Length(cands) > 0 then
      positions := [];
      if Length(cands) <= NC then
        positions := [1..Length(cands)];
      else
        positions := List([0..NC-1], ii -> 1 + Int(ii*Length(cands)/NC));
      fi;
      for i in positions do
        code := cands[i];
        E := BuildExt(data, code);
        rankE := Length(MinimalGeneratingSet(E));
        if rankE <= P.rank then
          dataE := Prepare(E);
          rE := ScanC(dataE);
          S1 := rE[1];
          kE := P.k + (p-1)*(1+S0);
          score := kE + (p-1)*(1+S1);
          candRec := rec(Q := E, k := kE, D := dataE.D, S0 := S0, S1 := S1,
                     score := score, rank := rankE, parent := pidx,
                     code := code, parentk := P.k);
          Add(children, candRec);
          Print("CHILD parent ", pidx, " code ", code, " rank ", rankE,
                " k ", kE, " D ", dataE.D, " S0 ", S0, " S1 ", S1,
                " score ", score, "\n");
        fi;
      od;
    fi;
  od;
  if Length(children) = 0 then Print("NO CHILDREN\n"); return []; fi;
  Sort(children, function(a,b)
    if a.score <> b.score then return a.score < b.score; fi;
    return a.k < b.k;
  end);
  beam := [];
  keys := [];
  for child in children do
    key := KeyOf(child.Q);
    if not key in keys then
      Add(keys, key);
      Add(beam, child);
    fi;
    if Length(beam) = B then break; fi;
  od;
  Print("BEAM s ", s, " kept ", Length(beam), " ms ", Runtime()-t0,
        " best k ", beam[1].k, " best score ", beam[1].score, "\n");
  for child in beam do
    Print("KEEP k ", child.k, " D ", child.D, " S0 ", child.S0,
          " S1 ", child.S1, " score ", child.score,
          " parent ", child.parent, " code ", child.code, "\n");
  od;
  return beam;
end;;

beam := [rec(Q := Image(IsomorphismPcGroup(SmallGroup(81,12))),
             k := 33, D := 7, rank := 3)];;
Print("BEAM BASE SmallGroup(81,12)\n");
for s in [4..maxSexp] do
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  beam := BeamStep(beam, s);
  if Length(beam) = 0 then break; fi;
  if LogInt(Size(beam[1].Q),p) > maxSexp+1 then Print("STOP EXP\n"); break; fi;
od;
Print("BEAM END\n");
QUIT;
