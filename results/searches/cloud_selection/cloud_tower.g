# Cloud-guided central C_p tower.
# At each level every central extension by C_p is built, its class
# number and lift profile are computed, and the cocycle with minimal
# class number is selected. The cloud of the quotient and the Fisher
# overlap with the child cloud are recorded.

LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;

BC := function(s1, n1, s2, n2)
  local d, c, m, bc;
  d := NewDictionary(0, true);
  for c in s1 do AddDictionary(d, String(c[1]), c[2]); od;
  bc := 0.0;
  for c in s2 do
    m := LookupDictionary(d, String(c[1]));
    if m <> fail then
      bc := bc + Sqrt(Float(m/n1)*Float(c[2]/n2));
    fi;
  od;
  return bc;
end;;

ForcedCount := function(Q)
  local n, cl, q, C;
  n := 0;
  for cl in ConjugacyClasses(Q) do
    q := Representative(cl);
    C := Centralizer(Q, q);
    if IsCyclic(C) and Size(Subgroup(Q, [q])) = Size(C) then
      n := n + 1;
    fi;
  od;
  return n;
end;;

StepOnce := function(Q, maxscan)
  local sQ, kQ, qcls, Mod, cs, cc, imgs, V, d, B, idx, total, codes,
        bestk, bestcodes, code, n, coeffs, c, ext, N, lp, k, chosen,
        chosenlp, chosenN, Sdesc, i, q, spec, bc, t0, kk, forced, s;

  sQ := CentralizerSpectrum(Q); kQ := sQ.classCount;
  qcls := ConjugacyClasses(Q);
  Print("STEP order ", Size(Q), " s ", LogInt(Size(Q),p), " k ", kQ,
        " eta ", Float(Log(Float(kQ))/Log(Float(Size(Q)))), " forced ", ForcedCount(Q), "\n");
  Print("  cloud ", sQ.spectrum, "\n");

  Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod); cc := TwoCohomology(Q, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  B := Basis(VectorSpace(GF(p), imgs)); d := Length(B);
  idx := List(B, b -> Position(imgs, b));
  Print("  H2 dim ", d, " candidates ", p^d - 1, "\n");
  total := p^d;
  if total - 1 > maxscan then
    Print("  SCAN TOO LARGE, stopping\n");
    return fail;
  fi;

  t0 := Runtime();
  bestk := -1; bestcodes := [];
  for code in [1..total-1] do
    n := code; coeffs := [];
    for j in [1..d] do Add(coeffs, n mod p); n := QuoInt(n,p); od;
    c := 0*cs[1];
    for j in [1..d] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
    ext := Extension(Q, Mod, c);
    N := ModuleOfExtension(ext);
    lp := ConjugacyLiftProfile(ext, N);
    k := lp.classCount;
    if bestk = -1 or k < bestk then
      bestk := k; bestcodes := [code];
    elif k = bestk then
      Add(bestcodes, code);
    fi;
  od;
  Print("  scan ms ", Runtime()-t0, " min k ", bestk,
        " minimizers ", Length(bestcodes), "\n");

  # deterministic tie-break: smallest code; record all minimizer groups
  code := bestcodes[1];
  n := code; coeffs := [];
  for j in [1..d] do Add(coeffs, n mod p); n := QuoInt(n,p); od;
  c := 0*cs[1];
  for j in [1..d] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  ext := Extension(Q, Mod, c);
  N := ModuleOfExtension(ext);
  chosenlp := ConjugacyLiftProfile(ext, N);
  spec := CentralizerSpectrum(ext);
  bc := BC(sQ.spectrum, Size(Q), spec.spectrum, Size(ext));
  Sdesc := [];
  for i in [1..Length(qcls)] do
    q := Representative(qcls[i]);
    if q <> One(Q) and chosenlp.liftCounts[i] = p then
      Add(Sdesc, [Size(qcls[i]), Size(Q)/Size(qcls[i])]);
    fi;
  od;
  if IdGroupsAvailable(Size(ext)) then
    Print("  CHOSEN code ", code, " coeffs ", coeffs, " id ", IdGroup(ext), "\n");
  else
    Print("  CHOSEN code ", code, " coeffs ", coeffs, " id n/a\n");
  fi;
  Print("  child k ", spec.classCount, " order ", Size(ext),
        " eta ", Float(Log(Float(spec.classCount))/Log(Float(Size(ext)))), "\n");
  Print("  S size ", Length(Sdesc), " Sdesc ", Sdesc, "\n");
  Print("  child cloud ", spec.spectrum, "\n");
  Print("  BC ", bc, " Hellinger2 ", 1.0-bc, "\n");
  return ext;
end;;

m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
maxscan := 3000;;
for lev in [1..12] do
  Qnew := StepOnce(Q, maxscan);
  if Qnew = fail then break; fi;
  Q := Qnew;
  if Size(Q) > 500000 then break; fi;
od;
Print("TOWER END\n");
QUIT;
