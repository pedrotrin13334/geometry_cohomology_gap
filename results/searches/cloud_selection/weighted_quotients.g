Read("nott_perms_7.g");;
J := Group(NOTT_GENS);;
Print("J order ", Size(J), " ngen ", Length(NOTT_GENS), "\n");;
# standard weights w_i = i: level t, high = generators with degree > t
for t in [1..6] do
  high := [t..6];
  H := Subgroup(J, NOTT_GENS{high});
  N := NormalClosure(J, H);
  Q := J/N;
  Print("STD t ", t, " high ", high, " order ", Size(Q), " k ", Length(ConjugacyClasses(Q)), "\n");
od;
# a merged weight: degrees 2..7 get weights 1,1,2,2,3,3
ws := [1,1,2,2,3,3];
for t in [1..3] do
  high := Filtered([1..6], p -> ws[p] > t);
  H := Subgroup(J, NOTT_GENS{high});
  N := NormalClosure(J, H);
  Q := J/N;
  Print("MRG t ", t, " high ", high, " order ", Size(Q), " k ", Length(ConjugacyClasses(Q)), "\n");
od;
QUIT;
