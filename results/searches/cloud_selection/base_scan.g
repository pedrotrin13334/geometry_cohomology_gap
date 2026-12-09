# Landscape of cohomological capacity versus class number.
# For each group of order 3^n, n = 4,5,6, compute the class number k,
# the dimension D = dim H^2(Q,F_3) with trivial coefficients, the number
# of classes with cyclic self-centralizer (forced), the generator rank,
# and whether the group is abelian.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
H2Dim := function(Q)
  local Mod, cs, cc;
  Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  if Length(cs) = 0 then return 0; fi;
  return Dimension(VectorSpace(GF(p), List(cs, c -> Image(cc.cohom, c))));
end;;
ForcedCount := function(Q, qcls)
  local n, cl, q, C;
  n := 0;
  for cl in qcls do
    q := Representative(cl);
    C := Centralizer(Q, q);
    if IsCyclic(C) and Size(Subgroup(Q, [q])) = Size(C) then n := n + 1; fi;
  od;
  return n;
end;;
Print("n,id,k,D,forced,rank,abelian,exponent,class\n");
for n in [4,5,6] do
  cnt := NumberSmallGroups(p^n);
  Print("# order 3^", n, " groups ", cnt, "\n");
  for i in [1..cnt] do
    Q := Image(IsomorphismPcGroup(SmallGroup(p^n, i)));
    qcls := ConjugacyClasses(Q);
    k := Length(qcls);
    D := H2Dim(Q);
    f := ForcedCount(Q, qcls);
    rk := Length(MinimalGeneratingSet(Q));
    Print(n, ",", i, ",", k, ",", D, ",", f, ",", rk, ",",
          IsAbelian(Q), ",", Exponent(Q), ",", NilpotencyClassOfGroup(Q), "\n");
  od;
od;
Print("BASE SCAN END\n");
QUIT;
