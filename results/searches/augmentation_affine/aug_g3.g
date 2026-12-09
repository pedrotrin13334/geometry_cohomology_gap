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
I2 := [];;
for a in AugBasis do for b in AugBasis do Add(I2, Prod(a,b)); od; od;
I3 := [];;
for a in I2 do for b in AugBasis do Add(I3, Prod(a,b)); od; od;
V := VectorSpace(F, AugBasis);;
W := VectorSpace(F, I3);;
Print("dim I ", Dimension(V), " dim I3 ", Dimension(W), "\n");
nat := NaturalHomomorphismBySubspace(V, W);;
M := Range(nat);;
Print("dim M ", Dimension(M), "\n");
mels := Elements(M);;
Print("module elements ", Length(mels), "\n");
gensQ := GeneratorsOfGroup(Q);;
# left multiplication matrix on the group algebra, then induced on M
actmats := [];;
for g in gensQ do
  mat := [];
  for i in [1..Length(elts)] do
    # left multiplication by g: basis vector e_i -> e_{g*elts[i]}
    v := List([1..Length(elts)], j -> Zero(F));
    v[LookupDictionary(pos, g*elts[i])] := One(F);
    Add(mat, v);
  od;
  Add(actmats, mat);
od;
# induced action on M: for each basis vector of M, map and record coordinates
B := Basis(M);;
perms := [];;
for mat in actmats do
  images := [];
  for b in B do
    pre := PreImagesRepresentative(nat, b);
    img := pre * mat;  # row vector times matrix
    Add(images, Image(nat, img));
  od;
  # matrix of the induced action in basis B
  A := List([1..Length(B)], i -> List([1..Length(B)], j -> Coefficients(B, images[i])[j]));
  Add(perms, A);
od;
# translations: basis vectors of M
trans := B;;
# build permutations on mels
permgens := [];;
for A in perms do
  perm := [];
  for x in mels do
    y := List([1..Length(B)], j -> Sum([1..Length(B)], i -> x[i]*A[i][j]));  # row vector x * A?
    Add(perm, Position(mels, y));
  od;
  Add(permgens, PermList(perm));
od;
for t in trans do
  perm := [];
  for x in mels do Add(perm, Position(mels, x + t)); od;
  Add(permgens, PermList(perm));
od;
G := Group(permgens);;
Print("affine group order ", Size(G), "\n");
Print("classes ", NrConjugacyClasses(G), "\n");
QUIT;
