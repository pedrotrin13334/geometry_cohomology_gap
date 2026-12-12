# field_orbit_scaling.g
# For q = p^f, compute the action of the Frobenius (field) automorphism
# on the conjugacy classes of SL(2,q) = PSL(2,q) for q even.
# The twist used in the hybrid tower has order f and acts on classes in
# orbits of size at most f, so the number of twisted classes is at least
# c/f.  This script measures the actual orbit count o and the ratio c/o.

frob_data := function(q)
  local p, f, G, cls, c, reps, F, frob, perm, i, img, j, o;
  p := SmallestRootInt(q);
  f := LogInt(q, p);
  G := SL(2, q);
  cls := ConjugacyClasses(G);
  c := Length(cls);
  reps := List(cls, Representative);
  F := FrobeniusAutomorphism(GF(q));
  frob := m -> List(m, row -> List(row, x -> Image(F, x)));
  perm := [];
  for i in [1..c] do
    img := frob(reps[i]);
    j := First([1..c], k -> img in cls[k]);
    Add(perm, j);
  od;
  o := Length(Orbits(Group(PermList(perm)), [1..c]));
  return rec(q := q, p := p, f := f, classes := c, orbits := o,
             ratio := Float(c/o));
end;

for q in [4, 8, 16, 32, 64, 128] do
  Print(frob_data(q), "\n");
od;

QUIT;
