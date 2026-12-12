# field_orbit_debug.g
q := 4;
p := SmallestRootInt(q);
f := LogInt(q, p);
G := SL(2, q);
cls := ConjugacyClasses(G);
c := Length(cls);
reps := List(cls, Representative);
F := FrobeniusAutomorphism(GF(q));
Print("q=", q, " f=", f, " c=", c, " order(F)=", Order(F), "\n");
Print("class sizes: ", List(cls, Size), "\n");
frob := m -> List(m, row -> List(row, x -> Image(F, x)));
perm := [];
for i in [1..c] do
  img := frob(reps[i]);
  j := First([1..c], k -> img in cls[k]);
  Print("class ", i, " -> ", j, "  rep=", reps[i], " img=", img, "\n");
  Add(perm, j);
od;
Print("perm = ", perm, "\n");
P := PermList(perm);
Print("PermList = ", P, "\n");
if P <> fail then
  Print("orbits = ", Orbits(Group(P)), "\n");
fi;
QUIT;
