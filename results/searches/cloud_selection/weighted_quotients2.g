Read("nott_perms_7.g");;
J := Group(NOTT_GENS);;
for high in [[4,6],[4,5,6],[3,6],[3,4,6],[2,4,6],[2,3,4,5,6]] do
  H := Subgroup(J, NOTT_GENS{high});
  N := NormalClosure(J, H);
  Q := J/N;
  Print("TEST high ", high, " order ", Size(Q), " k ", Length(ConjugacyClasses(Q)), "\n");
od;
QUIT;
