A6 := AlternatingGroup(6);;
G := WreathProduct(A6, A6);;
cls := ConjugacyClasses(G);;
for i in [1 .. Length(cls)] do
  g := Representative(cls[i]);;
  AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/a6_parallel/classes.tsv", "CLASS\t", String(i), "\t",
           JoinStringsWithSeparator(List(ListPerm(g, 36), String), ","),
           "\n");;
od;;
AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/a6_parallel/classes.tsv", "CLASSDONE\t", String(Length(cls)), "\n");;
QUIT;
