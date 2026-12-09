Q := SmallGroup(27, 3);;
F := GF(3);;
elts := Elements(Q);;
pos := NewDictionary(elts[1], true);;
for i in [1..Length(elts)] do AddDictionary(pos, elts[i], i); od;
Prod := function(a,b)
  local c, i, j, k;
  c := List([1..Length(elts)], j -> Zero(F));
  for i in [1..Length(elts)] do
    if a[i] <> Zero(F) then
      for j in [1..Length(elts)] do
        if b[j] <> Zero(F) then
          k := LookupDictionary(pos, elts[i]*elts[j]);
          c[k] := c[k] + a[i]*b[j];
        fi;
      od;
    fi;
  od;
  return c;
end;
AugBasis := [];;
for i in [2..Length(elts)] do
  v := List([1..Length(elts)], j -> Zero(F));
  v[1] := -One(F); v[i] := One(F);
  Add(AugBasis, v);
od;
B := AugBasis;;
for k in [1..4] do
  Print("dim I^", k, " = ", Dimension(VectorSpace(F, B)), "\n");
  if k < 4 then
    newB := [];;
    for a in B do for b in AugBasis do Add(newB, Prod(a,b)); od; od;
    B := newB;
  fi;
od;
QUIT;
