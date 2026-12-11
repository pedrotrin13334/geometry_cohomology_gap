B := TransitiveGroup(7,5);;
AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/profiles_census/PSL27.tsv", "TOP\tPSL27\t", String(Size(B)), "\t",
         String(LargestMovedPoint(B)), "\n");;
t0 := Runtime();;
cls := ConjugacyClasses(B);;
i := 0;;
for cl in cls do
  i := i + 1;;
  g := Representative(cl);;
  C := Centralizer(B, g);;
  cyc := Cycles(g, [1 .. LargestMovedPoint(B)]);;
  cycSets := List(cyc, Set);;
  ncyc := Length(cyc);;
  hist := 0 * [1 .. ncyc];;
  for clc in ConjugacyClasses(C) do
    c := Representative(clc);;
    img := List(cycSets, x -> OnSets(x, c));;
    perm := List([1 .. ncyc], j -> Position(cycSets, img[j]));;
    n := Length(Cycles(PermList(perm), [1 .. ncyc]));;
    hist[n] := hist[n] + Size(clc);;
  od;;
  AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/profiles_census/PSL27.tsv", "PROF\tPSL27\t", String(i), "\t",
           String(Size(C)), "\t", String(ncyc), "\t",
           JoinStringsWithSeparator(List(hist, String), ","), "\t",
           String(Runtime() - t0), "\n");;
od;;
AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/profiles_census/PSL27.tsv", "PROFDONE\tPSL27\t", String(Length(cls)), "\n");;
QUIT;
