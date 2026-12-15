SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("smallgrp");;

# Profile key of one normalized section: the collected centralizer sizes
# in E of its 16 cocycle values, written as "size:count" pairs.
ProfileKey := function(sizes)
  local c;
  c := Collected(sizes);
  Sort(c, function(a, b) return a[1] < b[1]; end);
  return JoinStringsWithSeparator(
    List(c, p -> Concatenation(String(p[1]), ":", String(p[2]))), ",");
end;;

ScanGroup := function(id)
  local E, A, act, ns, N, nelts, csize, Q, qelts, pi, t, pos1, idxs,
        tuples, tuple, sval, i, j, k, c, szs, keys, full, pairing, orb, orbkey,
        split, Ic, ic, nid, qid, p;
  E := SmallGroup(32, id);
  ns := Filtered(NormalSubgroups(E),
                 N -> Size(N) = 8 and IsAbelian(N) and Size(E / N) = 4);
  if Length(ns) = 0 then return; fi;
  A := AutomorphismGroup(E);
  act := function(pnt, a) return Image(a, pnt); end;
  for N in ns do
    nelts := Elements(N);
    csize := List(nelts, n -> Size(Centralizer(E, n)));
    Q := E / N;
    qelts := Elements(Q);
    pi := NaturalHomomorphismByNormalSubgroup(E, N);
    t := List(qelts, q -> PreImagesRepresentative(pi, q));
    pos1 := Position(qelts, One(Q));
    t[pos1] := One(E);
    idxs := Filtered([1..Length(qelts)], i -> i <> pos1);
    tuples := Cartesian(List(idxs, i -> [1..Length(nelts)]));
    keys := [];
    split := false;
    Ic := 100;
    for tuple in tuples do
      sval := ShallowCopy(t);
      for p in [1..Length(idxs)] do
        i := idxs[p];
        sval[i] := nelts[tuple[p]] * t[i];
      od;
      szs := [];
      ic := 0;
      for i in [1..Length(qelts)] do
        for j in [1..Length(qelts)] do
          k := Position(qelts, qelts[i] * qelts[j]);
          c := sval[i] * sval[j] * sval[k]^-1;
          if c <> One(E) then ic := ic + 1; fi;
          Add(szs, csize[Position(nelts, c)]);
        od;
      od;
      if ic = 0 then split := true; fi;
      if ic < Ic then Ic := ic; fi;
      Add(keys, ProfileKey(szs));
    od;
    full := Collected(keys);
    Sort(full, function(a, b) return a[1] < b[1]; end);
    full := JoinStringsWithSeparator(
      List(full, p -> Concatenation(p[1], "x", String(p[2]))), "|");
    pairing := JoinStringsWithSeparator(
      List([1..Length(qelts)], i -> JoinStringsWithSeparator(
        List([1..Length(qelts)], j ->
          String(Position(nelts, t[i] * t[j] * t[i]^-1 * t[j]^-1))), ",")),
      "/");
    orb := Orbit(A, N, act);
    orbkey := JoinStringsWithSeparator(
      SortedList(List(orb, Nx -> JoinStringsWithSeparator(
        List(SortedList(Elements(Nx)), String), ","))), "|");
    nid := IdGroup(N);
    qid := IdGroup(Q);
    Print("O32\t", id, "\t", nid[1], "\t", nid[2], "\t", qid[1], "\t",
          qid[2], "\t", split, "\t", Ic, "\t", full, "\t", pairing, "\t",
          orbkey, "\n");
  od;
end;;

if not IsBound(lo) then lo := 1; fi;
if not IsBound(hi) then hi := 51; fi;
for id in [lo..hi] do
  ScanGroup(id);
od;
QUIT;
