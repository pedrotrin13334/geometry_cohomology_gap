SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("smallgrp");;

# Colored orbital signature of the coset action G/H.
# The vertices are the right cosets.  The orbitals are the orbits of G on
# X x X.  For each pair (u,v) the color set is the set of centralizer
# sizes of the transporters g with u^g = v.  The signature records the
# orbital size and the color set for every pair.
ColoredSignature := function(G, H)
  local X, n, hm, img, elts, cs, pairs, orbs, O, p, u, v, sig, T, i;
  X := RightCosets(G, H);
  n := Length(X);
  hm := ActionHomomorphism(G, X, OnRight);
  img := Image(hm);
  elts := Elements(G);
  cs := List(elts, g -> Size(Centralizer(G, g)));
  pairs := Cartesian([1..n], [1..n]);
  orbs := Orbits(img, pairs, OnTuples);
  sig := [];
  for O in orbs do
    for p in O do
      u := p[1]; v := p[2];
      T := [];
      for i in [1..Length(elts)] do
        if u^Image(hm, elts[i]) = v then
          Add(T, cs[i]);
        fi;
      od;
      Add(sig, [Length(O), Set(T)]);
    od;
  od;
  Sort(sig);
  return sig;
end;;

ScanGroup := function(id)
  local G, cls, reps, chars, cvecs, use, sigs, i, j, same;
  G := SmallGroup(32, id);
  cls := ConjugacyClassesSubgroups(G);
  reps := List(cls, Representative);
  chars := List(reps, H -> PermutationCharacter(G, H));
  cvecs := List(chars, ch -> ValuesOfClassFunction(ch));
  use := [];
  for i in [1..Length(reps)] do
    for j in [i+1..Length(reps)] do
      if cvecs[i] = cvecs[j] then
        AddSet(use, i);
        AddSet(use, j);
      fi;
    od;
  od;
  sigs := List(use, i -> ColoredSignature(G, reps[i]));
  for i in [1..Length(use)] do
    for j in [i+1..Length(use)] do
      if cvecs[use[i]] = cvecs[use[j]] then
        same := sigs[i] = sigs[j];
        Print("BURN\t", id, "\t", Size(reps[use[i]]), "\t",
              Size(reps[use[j]]), "\t", QuoInt(Size(G), Size(reps[use[i]])),
              "\t", same, "\n");
      fi;
    od;
  od;
end;;

if not IsBound(lo) then lo := 1; fi;
if not IsBound(hi) then hi := 51; fi;
for id in [lo..hi] do
  ScanGroup(id);
od;
QUIT;
