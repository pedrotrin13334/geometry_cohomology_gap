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
#   4 = smallest transport load C1 = sum of centralizers of the split
#       classes, then largest Bhattacharyya overlap
#   5 = smallest moved mass M = sum of class sizes of the split classes,
#       then largest Bhattacharyya overlap
#
# Modes 4 and 5 are the transport policies.  The exact lift moves the
# mass 1/c of a split class from c to p c, so the class increment is the
# Wasserstein-1 cost k(E)-k(Q) = (p-1)|S+|, the moved mass is M/|Q|,
# and the second moment obeys M2(E) = M2(Q) + (p^2-1) C1.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
mode := 5;;
maxD := 9;;
maxSexp := 18;;
maxSecs := 7000;;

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

StepFast := function(Q)
  local P, n, qcls, kQ, reps, sizes, aexp, cgens, Mod, C, cs, cc,
        imgs, V, D, Bo, idx, dmod, wdata, t, q, de, t1, t2, w, j,
        total, bestS, bestcodes, code, nn, coeffs, Scls, S, specP,
        bc, bestBC, bestC1, bestM, C1, Mnum, chosen, inS, list, val, ok,
        k, specC, rank, c, score, oldscore,
        ext, t0, rankQ, codeTry, extTry, rankTry, firstExt, firstCode,
        firstRank, idxTry, ntry;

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

  total := p^D;
  bestS := -1; bestcodes := []; bestBC := -2.0; bestC1 := -1; bestM := -1;
  for code in [1..total-1] do
    nn := code; coeffs := [];
    for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
    inS := []; S := 0;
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
        if ok then S := S + 1; fi;
      fi;
    od;
    C1 := Size(Q); Mnum := 1;
    for t in [1..kQ] do
      if inS[t] then
        C1 := C1 + Size(Q)/sizes[t];
        Mnum := Mnum + sizes[t];
      fi;
    od;
    if bestS = -1 or S < bestS then
      bestS := S; bestcodes := [code]; bestBC := -2.0;
      bestC1 := C1; bestM := Mnum;
      if mode > 1 then
        specC := SpectrumChild(Q, qcls, reps, inS);
        bestBC := BCof(specP, Size(Q), specC, p*Size(Q));
      fi;
    elif S = bestS then
      if mode = 1 then
        Add(bestcodes, code);
      elif mode = 4 or mode = 5 then
        score := C1; if mode = 5 then score := Mnum; fi;
        oldscore := bestC1; if mode = 5 then oldscore := bestM; fi;
        if score < oldscore then
          bestcodes := [code]; bestC1 := C1; bestM := Mnum;
          specC := SpectrumChild(Q, qcls, reps, inS);
          bestBC := BCof(specP, Size(Q), specC, p*Size(Q));
        elif score = oldscore then
          specC := SpectrumChild(Q, qcls, reps, inS);
          bc := BCof(specP, Size(Q), specC, p*Size(Q));
          if bestBC = -2.0 or bc > bestBC then
            bestBC := bc; bestcodes := [code];
          elif bc = bestBC then
            Add(bestcodes, code);
          fi;
        fi;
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
    fi;
  od;
  Print("SCAN minS ", bestS, " nmin ", Length(bestcodes), " bestBC ", bestBC,
        " bestC1 ", bestC1, " bestM ", bestM,
        " ms ", Runtime()-t0, "\n");

  rankQ := Length(MinimalGeneratingSet(Q));
  firstCode := bestcodes[1];
  firstExt := fail; firstRank := -1;
  chosen := firstCode; ext := fail; rank := -1; ntry := 0;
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

m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
for lev in [1..40] do
  if LogInt(Size(Q),p) > maxSexp then Print("STOP EXP\n"); break; fi;
  if Runtime() > maxSecs*1000 then Print("STOP TIME\n"); break; fi;
  Qnew := StepFast(Q);
  if Qnew = fail then break; fi;
  Q := Qnew;
od;
Print("FAST TOWER END\n");
QUIT;
